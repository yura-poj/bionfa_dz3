#!/usr/bin/env bash
set -euo pipefail

RUN_ACCESSION="${RUN_ACCESSION:-SRR001666}"
RAW_DIR="${RAW_DIR:-data/raw}"
REF_DIR="${REF_DIR:-data/reference}"
REF_URL="${REF_URL:-https://ftp.ncbi.nlm.nih.gov/genomes/all/GCF/000/005/845/GCF_000005845.2_ASM584v2/GCF_000005845.2_ASM584v2_genomic.fna.gz}"
FASTQ1_URL="${FASTQ1_URL:-https://ftp.sra.ebi.ac.uk/vol1/fastq/SRR001/SRR001666/SRR001666_1.fastq.gz}"
FASTQ2_URL="${FASTQ2_URL:-https://ftp.sra.ebi.ac.uk/vol1/fastq/SRR001/SRR001666/SRR001666_2.fastq.gz}"
FASTQ1_MD5="${FASTQ1_MD5:-5adf40fe219dc0afdf56be037d3a3ff6}"
FASTQ2_MD5="${FASTQ2_MD5:-9dd454e0fb0d25f0f001cb1b1cadb544}"

mkdir -p "$RAW_DIR" "$REF_DIR"

if ! command -v gzip >/dev/null 2>&1; then
  echo "ERROR: gzip not found." >&2
  exit 1
fi

check_md5() {
  local expected="$1"
  local file="$2"
  local actual

  if command -v md5sum >/dev/null 2>&1; then
    echo "${expected}  ${file}" | md5sum -c -
    return
  fi

  if command -v md5 >/dev/null 2>&1; then
    actual="$(md5 -q "$file")"
    if [[ "$actual" != "$expected" ]]; then
      echo "ERROR: MD5 mismatch for $file: expected $expected, got $actual" >&2
      exit 1
    fi
    echo "$file: OK"
    return
  fi

  echo "ERROR: neither md5sum nor md5 found." >&2
  exit 1
}

echo "Downloading full paired FASTQ for ${RUN_ACCESSION} to ${RAW_DIR}"
curl -L "$FASTQ1_URL" -o "${RAW_DIR}/${RUN_ACCESSION}_1.fastq.gz"
curl -L "$FASTQ2_URL" -o "${RAW_DIR}/${RUN_ACCESSION}_2.fastq.gz"

check_md5 "$FASTQ1_MD5" "${RAW_DIR}/${RUN_ACCESSION}_1.fastq.gz"
check_md5 "$FASTQ2_MD5" "${RAW_DIR}/${RUN_ACCESSION}_2.fastq.gz"

echo "Downloading E. coli reference to ${REF_DIR}"
curl -L "$REF_URL" -o "${REF_DIR}/ecoli_k12_mg1655.fna.gz"
gunzip -f "${REF_DIR}/ecoli_k12_mg1655.fna.gz"

echo "FASTQ:"
ls -lh "${RAW_DIR}/${RUN_ACCESSION}"_*.fastq.gz
echo "Reference:"
ls -lh "${REF_DIR}/ecoli_k12_mg1655.fna"
