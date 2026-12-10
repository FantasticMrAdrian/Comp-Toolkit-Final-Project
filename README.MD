{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "16ece90b-92a2-4a7e-b110-b299c3a38500",
   "metadata": {},
   "source": [
    "### The purpose of this code is to aggregate and combine multiple output files that the Loligo Systems provides after running multiple respirometry trials."
   ]
  },
  {
   "cell_type": "markdown",
   "id": "77e8efc5-7df4-40f7-a1e6-945b9ba09aea",
   "metadata": {},
   "source": [
    "### **Setup**"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "0bfec1b6-4150-411e-8e19-8c52a9f5a348",
   "metadata": {},
   "source": [
    "For this code to work three packages must be installed: glob, os, and pandas as pd.\n",
    "- Glob finds files that match a specified filename pattern.\n",
    "- os provides tools for navigating directories and working with file paths\n",
    "- pandas as pd is used to clean, transform, and analyze structured data"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "75b6c17f-3d3b-43d7-b4d2-dcf0cca47c35",
   "metadata": {},
   "source": [
    "### **Input and Usage**"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "82020732-f410-406a-9ca7-fa5f2b1d157a",
   "metadata": {},
   "source": [
    "When running a respirometry set-up, it is encourgaed to run a three-part trial sequence: pre-blank, the actual trial, and post-blank. \n",
    "- The actual trial captures the oxygen consumption of the organism within the chamber.\n",
    "- Both pre-and-post-blank run capture any background microbial respiration\n",
    "\n",
    "\n",
    "\n",
    "\n",
    "These are also separately provided as raw and calculated (abbr. as calc by Loligo) csv files, and ar3 documents per each chamber. As you run multiple respirometry chambers at the same time, the amount of files in your folder become overly abundant (Figure 1; ar3 files are not shown). For the purpose of this code, an example folder containing only the calcualted csv files are provided (Figure 2), although I recommend keeping both the raw, calculated, and ar3 data the Loligo Systems provides you in the same folder as shown Figure 1. \n",
    "\n",
    "### Figure 1\n",
    "![all files example](allfiles-example.png)\n",
    "### Figure 2\n",
    "![resp file setup](filesetup.png)\n",
    "\n",
    "\n",
    "To begin, all the Loligo csv files should be kept in one folder, this will be the input for the code. By default, the file names only contain the project name and chamber number, so for this code it is important to rename which of the three-trial runs are the actual trial (idenitfied as solely chamber), pre blank, and post (Figure 2). From here, the code will identify all the files ending in .csv by using glob and separate the actual, pre blank, and post chamber trials from eachother. \n"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "17b7b8ba-4843-49f2-9280-4b7d1a1e42a8",
   "metadata": {},
   "source": [
    "### **Output**"
   ]
  },
  {
   "cell_type": "markdown",
   "id": "c85ba14c-33b1-4480-b744-d1aee149d804",
   "metadata": {},
   "source": [
    "The final output file for this code will be a csv file that containts the aggregated respirometry input files into 9 distinct columns (example of code down below). Throughout the code are provided annotations to help with reproducibility. \n",
    "\n",
    "4. Select the columns for the final CSV\n",
    "final_data = final_data[\n",
    "    [\n",
    "      -  \"species\",\n",
    "      -  \"ID\",        \n",
    "      -  \"type\",  --> actual chamber, pre blank, post chamber\n",
    "      -  \"trial\",\n",
    "      -  \"Slope [% air sat./hour]\",\n",
    "      -  \"MO₂ [mg/kg/h]\",\n",
    "      -  \"R²\",\n",
    "       - \"O₂ Max [% air sat.]\",\n",
    "       - \"O₂ Min [% air sat.]\"\n",
    "    ]\n",
    "]"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "5e5a1b48-2227-4db2-b6ac-351dd5af020b",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Bash",
   "language": "bash",
   "name": "bash"
  },
  "language_info": {
   "codemirror_mode": "shell",
   "file_extension": ".sh",
   "mimetype": "text/x-sh",
   "name": "bash"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
