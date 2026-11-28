# convert_arff.py
# Convert the UCI Website Phishing dataset from ARFF format to CSV format

def main():
    try:
        # 1. Read all lines from the ARFF file
        filename = "PhishingData.arff"
        with open(filename, "r") as file_object:
            lines = file_object.readlines()

        column_names = []   # names from @attribute lines
        data_rows = []      # lines after @data
        in_data = False     # becomes True after we see @data

        # 2. Go through each line
        for line in lines:
            line = line.strip()
            if line == "" or line.startswith("%"):   # skip empty lines and comments
                continue
            if line.lower().startswith("@attribute"):
                parts = line.split()
                column_names.append(parts[1])        # 2nd word is the column name
            elif line.lower().startswith("@data"):
                in_data = True
            elif in_data:
                data_rows.append(line)

        # 3. Write the CSV file: header first, then the data rows
        with open("phishing.csv", "w") as file_object:
            file_object.write(",".join(column_names) + "\n")
            for row in data_rows:
                file_object.write(row + "\n")

        print("Columns:", column_names)
        print("Rows written:", len(data_rows))
        print("Saved as phishing.csv")
    except:
        print("Error: could not convert PhishingData.arff")

main()