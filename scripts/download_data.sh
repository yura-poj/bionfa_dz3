#!/usr/bin/env bash
set -euo pipefail

RUN_ACCESSION="${RUN_ACCESSION:-SRR001666}"
MAX_SPOTS="${MAX_SPOTS:-100000}"
RAW_DIR="${RAW_DIR:-data/raw}"
REF_DIR="${REF_DIR:-data/reference}"
REF_URL="${REF_URL:-https://ftp.ncbi.nlm.nih.gov/genomes/all/GCF/000/005/845/GCF_000005845.2_ASM584v2/GCF_000005845.2_ASM584v2_genomic.fna.gz}"

mkdir -p "$RAW_DIR" "$REF_DIR"

if ! command -v fasterq-dump >/dev/null 2>&1; then
  echo "ERROR: fasterq-dump not found. Install sra-tools first." >&2
  exit 1
fi

if ! command -v gzip >/dev/null 2>&1; then
  echo "ERROR: gzip not found." >&2
  exit 1
fi

echo "Downloading ${RUN_ACCESSION} first ${MAX_SPOTS} spots to ${RAW_DIR}"
fasterq-dump "$RUN_ACCESSION" \
  --split-files \
  --outdir "$RAW_DIR" \
  -X "$MAX_SPOTS" \
  --progress

gzip -f "${RAW_DIR}/${RUN_ACCESSION}"_*.fastq

echo "Downloading E. coli reference to ${REF_DIR}"
curl -L "$REF_URL" -o "${REF_DIR}/ecoli_k12_mg1655.fna.gz"
gunzip -f "${REF_DIR}/ecoli_k12_mg1655.fna.gz"

echo "FASTQ:"
ls -lh "${RAW_DIR}/${RUN_ACCESSION}"_*.fastq.gz
echo "Reference:"
ls -lh "${REF_DIR}/ecoli_k12_mg1655.fna"
