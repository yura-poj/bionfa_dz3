#!/usr/bin/env bash
set -euo pipefail

FASTQ1="${FASTQ1:-data/raw/SRR001666_1.fastq.gz}"
FASTQ2="${FASTQ2:-data/raw/SRR001666_2.fastq.gz}"
REFERENCE="${REFERENCE:-data/reference/ecoli_k12_mg1655.fna}"
SAMPLE="${SAMPLE:-SRR001666}"
WORK_DIR="${WORK_DIR:-data/work}"
RESULTS_DIR="${RESULTS_DIR:-results}"
LOG_DIR="${LOG_DIR:-logs}"
THRESHOLD="${THRESHOLD:-90}"

mkdir -p "$WORK_DIR" "$RESULTS_DIR" "$LOG_DIR"
LOG_FILE="${LOG_DIR}/bash_algorithm_${SAMPLE}.log"
FLAGSTAT_FILE="${RESULTS_DIR}/samtools_flagstat.txt"
RESULT_FILE="${RESULTS_DIR}/mapping_quality_result.txt"

exec > >(tee "$LOG_FILE") 2>&1

require_tool() {
  if ! command -v "$1" >/dev/null 2>&1; then
    echo "ERROR: required tool '$1' not found"
    exit 1
  fi
}

require_file() {
  if [[ ! -s "$1" ]]; then
    echo "ERROR: required file '$1' is missing or empty"
    exit 1
  fi
}

require_tool fastqc
require_tool bwa
require_tool samtools
require_tool python3
require_file "$FASTQ1"
require_file "$FASTQ2"
require_file "$REFERENCE"

echo "[1/7] FastQC"
fastqc "$FASTQ1" "$FASTQ2" --outdir "$RESULTS_DIR"
for report in "${RESULTS_DIR}"/*_fastqc.zip "${RESULTS_DIR}"/*_fastqc.html; do
  [[ -e "$report" ]] || continue
  base="$(basename "$report")"
  [[ "$base" == "${SAMPLE}_"* ]] && continue
  mv "$report" "${RESULTS_DIR}/${SAMPLE}_${base}"
done

echo "[2/7] bwa index"
if [[ ! -s "${REFERENCE}.bwt" ]]; then
  bwa index "$REFERENCE"
fi

echo "[3/7] bwa mem"
bwa mem "$REFERENCE" "$FASTQ1" "$FASTQ2" > "${WORK_DIR}/${SAMPLE}.sam"

echo "[4/7] samtools view"
samtools view -bS "${WORK_DIR}/${SAMPLE}.sam" -o "${WORK_DIR}/${SAMPLE}.bam"

echo "[5/7] samtools flagstat"
samtools flagstat "${WORK_DIR}/${SAMPLE}.bam" > "$FLAGSTAT_FILE"
cat "$FLAGSTAT_FILE"

echo "[6/7] parse mapped percent"
MAPPED_PERCENT="$(python3 scripts/parse_flagstat.py "$FLAGSTAT_FILE" | sed -n '1p')"
STATUS="$(awk -v p="$MAPPED_PERCENT" -v t="$THRESHOLD" 'BEGIN { if (p > t) print "OK"; else print "not OK" }')"
{
  printf 'Sample: %s\n' "$SAMPLE"
  printf 'Mapped reads: %.2f%%\n' "$MAPPED_PERCENT"
  printf 'Threshold: > %.2f%%\n' "$THRESHOLD"
  printf 'Status: %s\n' "$STATUS"
} | tee "$RESULT_FILE"

if [[ "$STATUS" != "OK" ]]; then
  echo "[7/7] mapping quality is not OK; stop before sorting and variant calling"
  exit 0
fi

echo "[7/7] samtools sort and freebayes"
samtools sort "${WORK_DIR}/${SAMPLE}.bam" -o "${WORK_DIR}/${SAMPLE}.sorted.bam"
samtools index "${WORK_DIR}/${SAMPLE}.sorted.bam"

if command -v freebayes >/dev/null 2>&1; then
  freebayes -f "$REFERENCE" "${WORK_DIR}/${SAMPLE}.sorted.bam" > "${RESULTS_DIR}/${SAMPLE}.vcf"
else
  echo "WARNING: freebayes not found; sorted BAM created, VCF skipped"
fi

echo "Finished"
