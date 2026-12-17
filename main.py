import os

LINE = 'Dad: "Never pay a tradesman—online videos teach you." I own 214 tools; the plumber I finally hired photographs my ruined bathroom for ads.'

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
