# Dataset: CIC-IDS2017

## Source

- **Name:** CIC-IDS2017 (Canadian Institute for Cybersecurity Intrusion Detection Evaluation Dataset)
- **Website:** https://www.unb.ca/cic/datasets/ids-2017.html
- **Publisher:** Canadian Institute for Cybersecurity, University of New Brunswick
- **Required citation:** Iman Sharafaldin, Arash Habibi Lashkari, Ali A. Ghorbani, *"Toward Generating a New Intrusion Detection Dataset and Intrusion Traffic Characterization"*, ICISSP 2018.

## Download steps

1. Visit the website above.
2. Find the **"MachineLearningCSV.zip"** link (approx. 250–300 MB).
3. Complete the short form to receive the download link.
4. Download and unzip. Place the 8 CSV files directly in `data/raw/`.
5. Run `python scripts/verify_data.py` to confirm they're all present.

## Files

| File | Day | Main attack types |
|------|-----|-------------------|
| `Monday-WorkingHours.pcap_ISCX.csv` | Monday | BENIGN only (baseline day) |
| `Tuesday-WorkingHours.pcap_ISCX.csv` | Tuesday | FTP-Patator, SSH-Patator |
| `Wednesday-workingHours.pcap_ISCX.csv` | Wednesday | DoS Hulk, DoS GoldenEye, DoS slowloris, DoS Slowhttptest, Heartbleed |
| `Thursday-WorkingHours-Morning-WebAttacks.pcap_ISCX.csv` | Thursday morning | Web Attack: Brute Force, XSS, SQL Injection |
| `Thursday-WorkingHours-Afternoon-Infilteration.pcap_ISCX.csv` | Thursday afternoon | Infiltration |
| `Friday-WorkingHours-Morning.pcap_ISCX.csv` | Friday morning | Bot |
| `Friday-WorkingHours-Afternoon-DDos.pcap_ISCX.csv` | Friday afternoon | DDoS |
| `Friday-WorkingHours-Afternoon-PortScan.pcap_ISCX.csv` | Friday afternoon | PortScan |

## Schema (high level)

- **78 numeric features** per flow. Grouped by:
  - Flow duration and inter-arrival times (IAT)
  - Packet counts and lengths (forward/backward)
  - TCP flags (SYN, ACK, FIN, RST, PSH, URG)
  - Window sizes
  - Bulk-transfer rates
- **1 label column** `Label`: BENIGN or a specific attack name. There are 15 labels in total.

## Known issues

- **Class imbalance:** BENIGN dominates (~80%). Rare attacks (Heartbleed, SQL Injection, Infiltration) have only a handful of samples.
- **Duplicates:** the dataset has many exact duplicate rows.
- **Label noise:** some flows are mislabeled in the source.
- **Synthetic origin:** captured in a lab testbed, not a real network. Real-world generalization is limited.
- **`inf` values:** rate features like `Flow Bytes/s` contain `inf` when duration is 0.

## Cleaning decisions

(Documented as they're made in Phase 3.)

## License and redistribution

The dataset is provided by UNB for research use under their terms. **The raw CSVs are NOT committed to this repository** (see `.gitignore`); users download them directly from the source. Do not redistribute the data outside its terms.
