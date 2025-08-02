records = [
{'name':"rice","price":120,"category":"grocery"},
{'name':"sugar","price":220,"category":"grocery"},
{'name':"wheat","price":320,"category":"grocery"},
{'name':"cereal","price":420,"category":"grocery"},
]

with open('grocery.txt',"w") as file:
    file.write("\tID\tNAME\tPRICE\tCATEGORY\n")
    for i in range(len(records)):
        r=records[i]
        file.write(f"\t{i+1}\t{r['name']}\t{r['price']}\t{r['category']}\n")

print("File written into grocery.txt successfully\n")

grocery_record=[]
with open('grocery.txt',"r") as file:
   read_lines=file.readlines()
   for lines in read_lines[1:]:
        parts = lines.strip().split("\t")
        r={
            'name': parts[1],
            'price': int(parts[2]),
            'category': parts[3]
        }
        grocery_record.append(r)

for rec in grocery_record:
    print(rec)
