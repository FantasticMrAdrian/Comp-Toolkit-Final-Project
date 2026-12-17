### The purpose of this code is to aggregate and combine multiple output files that Loligo Systems provides after running multiple respirometry trials. 

### **Setup**

For this code to work, three packages must be installed: glob, os, and pandas as pd.
- Glob finds files that match a specified filename pattern.
- os provides tools for navigating directories and working with file paths
- pandas as pd is used to clean, transform, and analyze structured data

### **Input and Usage**
When running a respirometry set-up, it is encouraged to run a three-part trial sequence: pre-blank, the actual trial, and post-blank. 
- The actual trial captures the oxygen consumption of the organism within the chamber.
- Both pre- and post-blank runs capture any background microbial respiration


These are also separately provided as raw and calculated (abbr. as calc by Loligo) CSV files, and ar3 documents per chamber. As you run multiple respirometry chambers at the same time, the number of files in your folder becomes overly abundant (Figure 1; ar3 files are not shown). For the purpose of this code, an example folder containing only the calculated CSV files are provided (Figure 2), although I recommend keeping both the raw, calculated, and ar3 data that Loligo Systems provides you in the same folder as shown Figure 1. 

These are also separately provided as raw and calculated (abbr. as calc by Loligo) CSV files, and ar3 documents for each chamber. As you run multiple respirometry chambers at the same time, the number of files in your folder becomes overly abundant (Figure 1; ar3 files are not shown). For the purpose of this code, an example folder (FR-06232026) containing only the calculated CSV files are provided (Figure 2), although I recommend keeping both the raw, calculated, and ar3 data the Loligo Systems provides you in the same folder as shown Figure 1. 


### Figure 1
![all files example](figure1.png)
### Figure 2
![resp file setup](figure2.png)


To begin, all the Loligo CSV files should be kept in one folder; this will be the input for the code. By default, the file names only contain the project name and chamber number, so for this code it is important to rename the three-trial runs as the actual trial (identified solely by chamber), pre-blank, and post (Figure 2). From here, the code will identify all the files ending in .csv by using glob and separate the actual, pre-blank, and post chamber trials from each other. 

**IMPORTANT:**
The Python script can be executed within a Jupyter Notebook (RespFileGather.ipynb). However, I have also included a Python file (RespFileGather.py). If you intend to execute the script directly from the command line using Python3, do as follows:

**1. Clone the Repository:**
git clone https://github.com/FantasticMrAdrian/Comp-Toolkit-Final-Project.git

**2. Navigate to the project directory:**
cd Comp-Toolkit-Final-Project

**3. Install the required packages for this script:** glob, os, and pandas as pd

**4. Run the script:**
python3 RespFileGather.py

**Note:** Ensure that the input data folder (FR-06232026) is located in the project directory before executing the script. The script will generate a combined CSV file containing the processed respirometry measurements.

### **Output**
The final output file for this code will be a CSV file that contains the aggregated respirometry input files in 9 distinct columns (example of code below). Throughout the code are provided annotations to help with reproducibility. 

The final output file for this code will be a CSV file that contains the aggregated respirometry input files in 9 distinct columns (example of code down below). Throughout the code, annotations are provided to help with reproducibility. 

4. Select the columns for the final CSV
final_data = final_data[
    [
      -  "species",
      -  "ID",        
      -  "type",  --> actual chamber, pre-blank, post-chamber
      -  "trial",
      -  "Slope [% air sat./hour]",
      -  "MO₂ [mg/kg/h]",
      -  "R²",
       - "O₂ Max [% air sat.]",
       - "O₂ Min [% air sat.]"
    ]
]


