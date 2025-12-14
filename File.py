numOfError = 0

with open("server_log.txt", "r") as infile, open("errors_only.txt", "w") as outfile:
    for line in infile:
        if line.startswith("ERROR"):
            outfile.write(line)
            numOfError += 1

    outfile.write("\n")
    outfile.write(f"Total number of errors found: {numOfError}\n")
