import os

ENTRY = "Everyone wore matching pyjamas for the Christmas-morning photo; the last mince pie refused, so I ate the outlier."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
