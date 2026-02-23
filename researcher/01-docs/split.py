import pandas as pd
import os

input_file = "/Users/esu/Desktop/Github/pcgl/pan-canadian-genome-library.github.io/researcher/01-docs/phenotype.csv"
output_root = "/Users/esu/Desktop/Github/pcgl/pan-canadian-genome-library.github.io/researcher/01-docs"
chunk_size = 1  # rows per chunk

#os.makedirs(output_dir, exist_ok=True)

chunk_iter = pd.read_csv(input_file, chunksize=chunk_size)

for i, chunk in enumerate(chunk_iter, start=1):
	base_file=input_file.split("/")[-1].replace(".csv","").replace(".tsv","")
	output_dir="%s/%s_%s" % (output_root,base_file,str(i))
	os.makedirs(output_dir, exist_ok=True)
	output_file = "%s/%s.csv" % (output_dir,base_file)
    
	chunk.to_csv(
	output_file,
	index=False,
	sep=",",
	encoding="utf-8-sig"  # UTF-8 with BOM
	)

	print(output_dir,output_file)

print("Splitting complete.")