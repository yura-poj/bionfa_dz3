# Загруженные прочтения из NCBI SRA

Для задания выбран организм **Escherichia coli str. K-12 substr. MG1655** и paired-end WGS run:

- NCBI SRA experiment: https://www.ncbi.nlm.nih.gov/sra/SRX000430
- Run accession: `SRR001666`
- Layout: paired-end
- Организм: `Escherichia coli str. K-12 substr. MG1655`
- Комментарий: полный run большой, поэтому для локальной проверки в `scripts/download_data.sh` по умолчанию скачивается подвыборка первых `100000` spots через `fasterq-dump -X`.

Референсный геном:

- NCBI assembly: https://www.ncbi.nlm.nih.gov/assembly/GCF_000005845.2/
- FASTA: https://ftp.ncbi.nlm.nih.gov/genomes/all/GCF/000/005/845/GCF_000005845.2_ASM584v2/GCF_000005845.2_ASM584v2_genomic.fna.gz
- Локальная копия в репозитории: `data/reference/ecoli_k12_mg1655.fna`
- SHA-256 локальной копии: `53bb6a51b6e92139ced1e38f74b7938781027c52200922ff03718c2237d23bb4`
