#!/usr/bin/env python
# coding: utf-8



# In[5]:


# 1. Import packages
# ------------------------------------------------------------

import glob  # Finds files that match a specified filename pattern
import os    # Provides tools for navigating directories and working with file paths
import pandas as pd 


# In[6]:


# 2. Define the data directory
# ------------------------------------------------------------

data_dir = "FR-06232026"  # Folder containing the respirometry data files


# In[7]:


# 3. Identify all CSV files
# ------------------------------------------------------------

all_files = glob.glob(
    os.path.join(data_dir, "*.csv")
)

# os.path.join() combines the directory name and filename pattern
# into a single file path.

# glob.glob() searches the specified directory for all files
# ending in .csv and returns their paths as a list.


# ### Extracting **actual chamber** calculated files

# In[8]:


# 4. Identify actual chamber calculated files
# ------------------------------------------------------------

chamber_files = [
    file for file in all_files
    if "chamber#" in os.path.basename(file)
    and "pre blank" not in os.path.basename(file).lower()
    and "post chamber" not in os.path.basename(file).lower()
    and os.path.basename(file).endswith("calc_0001.csv")
]

# This list comprehension filters the CSV files based on
# specific filename requirements.

# os.path.basename() extracts the filename without its directory path.

# "chamber#" identifies files associated with an actual chamber.

# The "pre blank" and "post chamber" conditions exclude background
# measurements taken before and after the organism was in the chamber.

# .lower() converts the filename to lowercase to make the search
# independent of capitalization.

# .endswith() ensures that only calculated data files are selected,
# excluding raw data files.

# The resulting list contains the file paths of the actual chamber
# calculated data files without modifying the original filenames.


# In[9]:


# 5. Sort chamber filenames in numerical order
# ------------------------------------------------------------

chamber_files = sorted(
    chamber_files,
    key=lambda x: int(
        os.path.basename(x).split("chamber#")[1].split("_")[0]
    )
)

# sorted() arranges the chamber_files list in ascending order.
#
# key=lambda x: tells Python which part of each filename to use
# when determining the sorting order.
#
# os.path.basename(x) extracts the filename without its directory path.
#
# .split("chamber#")[1] separates the filename at "chamber#"
# and selects the text immediately following it.
#
# .split("_")[0] separates that remaining text at the next underscore
# and extracts only the chamber number.
#
# int() converts the chamber number from a string (text) into an
# integer (number), allowing Python to sort numerically rather
# than alphabetically.


# In[10]:


# 6. Read each chamber CSV file
# ------------------------------------------------------------

chamber_data = []

for file in chamber_files:

    data = pd.read_csv(
        file,
        encoding="utf-16",
        sep="\t",
        skiprows=39
    )

    chamber_data.append((file, data))

# chamber_data = [] creates an empty list to store the data
# from each chamber.
#
# for file in chamber_files: loops through each chamber CSV file.
#
# pd.read_csv() reads the CSV file and stores its measurements
# in a pandas DataFrame.
#
# encoding="utf-16" specifies the file's text encoding.
#
# sep="\t" tells pandas that columns are separated by tabs.
#
# skiprows=39 skips the first 39 rows of metadata.
#
# chamber_data.append((file, data)) stores the filename and
# its corresponding measurements in our chamber_data list.
#
# By keeping the filename we can later identify the chamber
# number and generate its corresponding animal ID.


# In[11]:


# 7. Check that the files were read correctly
# ------------------------------------------------------------

print("Number of chamber files:", len(chamber_data))

for file, data in chamber_data:
    print(os.path.basename(file), data.shape)


# ### Extracting **pre blank chamber** calculated files

# In[12]:


### 1. Identify pre-blank chamber files
# ------------------------------------------------------------

preblank_files = [
    file for file in all_files
    if "chamber#" in os.path.basename(file)
    and "pre blank" in os.path.basename(file).lower()
    and "post chamber" not in os.path.basename(file).lower()
    and os.path.basename(file).endswith("calc_0001.csv")]


# In[13]:


# 2. Sort chamber filenames in numerical order
# ------------------------------------------------------------
preblank_files = sorted(
    preblank_files,
    key=lambda x: int(
        os.path.basename(x).split("chamber#")[1].split("_")[0]))


# In[14]:


# 3. Read each chamber CSV file
# ------------------------------------------------------------
preblank_data = []

for file in preblank_files:

    data = pd.read_csv(
        file,
        encoding="utf-16",
        sep="\t",
        skiprows=39
    )

    preblank_data.append((file, data))


# In[15]:


# 4. Check that the files were read correctly
# ------------------------------------------------------------
print("Number of chamber files:", len(preblank_data))

for file, data in preblank_data:
    print(os.path.basename(file), data.shape)


# ### Exctracting **post chamber** calculate files

# In[16]:


### 1. Identify pre-blank chamber files
# ------------------------------------------------------------

post_files = [
    file for file in all_files
    if "chamber#" in os.path.basename(file)
    and "post chamber" in os.path.basename(file).lower()
    and "pre blank" not in os.path.basename(file).lower()
    and os.path.basename(file).endswith("calc_0001.csv")]


# In[17]:


# 2. Sort chamber filenames in numerical order
# ------------------------------------------------------------
post_files = sorted(
    post_files,
    key=lambda x: int(
        os.path.basename(x).split("chamber#")[1].split("_")[0]))


# In[18]:


# 3. Read each chamber CSV file
# ------------------------------------------------------------
post_data = []

for file in post_files:

    data = pd.read_csv(
        file,
        encoding="utf-16",
        sep="\t",
        skiprows=39
    )

    post_data.append((file, data))


# In[19]:


# 4. Check that the files were read correctly
# ------------------------------------------------------------
print("Number of chamber files:", len(post_data))

for file, data in post_data:
    print(os.path.basename(file), data.shape)


# ### Combining the three datasets

# In[20]:


# 1. Combine pre-blank, actual chamber, and post-chamber data
# ------------------------------------------------------------

combined_data = []

# Add pre-blank measurements
for file, data in preblank_data:
    combined_data.append((file, data, "PB"))

# Add actual chamber measurements
for file, data in chamber_data:
    combined_data.append((file, data, "A"))

# Add post-chamber measurements
for file, data in post_data:
    combined_data.append((file, data, "PT"))

# combined_data = [] creates an empty list to store all three
# types of measurements.
#
# Each loop goes through the corresponding list of filenames
# and DataFrames.
#
# append() stores the filename, measurement data, and a phase
# identifier together.
#
# PB = pre-blank
# A = actual chamber
# PT = post-chamber


# In[21]:


# 2. Add identification columns to each dataset
# ------------------------------------------------------------

processed_data = []

for file, data, phase_id in combined_data:

    # Extract the chamber number from the filename
    chamber_number = int(
        os.path.basename(file).split("chamber#")[1].split("_")[0]
    )

    # Assign the species, individual ID, phase, and trial
    data["species"] = "Species name"
    data["ID"] = "SP" + str(chamber_number) + "-" + phase_id
    data["type"] = {
        "A": "actual chamber",
        "PB": "pre blank",
        "PT": "post chamber"
    }[phase_id]
    data["trial"] = 1

    processed_data.append(data.copy())

# chamber_number extracts the individual chamber number from
# the original filename.
#
# The species column receives the scientific name of the fish.
#
# The ID column combines "OM", the chamber number, and the
# phase identifier (for example, OM1-A or OM1-PB).
#
# The type column provides a readable description of the phase.
#
# The trial column assigns 1 to every measurement.
#
# processed_data.append() stores the processed measurements
# in a new list. .copy() keeps the original DataFrames unchanged.


# In[22]:


# 3. Combine all measurements into one table
# ------------------------------------------------------------

final_data = pd.concat(processed_data, ignore_index=True)

# pd.concat() combines all the individual DataFrames into
# one continuous table.
#
# ignore_index=True creates a new sequential row index
# instead of retaining the original row numbers from each file.


# In[23]:


# 4. Select the columns for the final CSV
# ------------------------------------------------------------

final_data = final_data[
    [
        "species",
        "ID",
        "type",
        "trial",
        "Slope [% air sat./hour]",
        "MO₂ [mg/kg/h]",
        "R²",
        "O₂ Max [% air sat.]",
        "O₂ Min [% air sat.]"
    ]
]

# This selects the nine columns we want to retain.


# In[24]:


# 5. Export the combined dataset
# ------------------------------------------------------------

output_file = "Species_combined_respirometry_data.csv"

final_data.to_csv(output_file, index=False)

# to_csv() exports the DataFrame as a new CSV file.
#
# index=False prevents pandas from adding an extra row-number
# column to the exported file.
#
# This creates a new file and does not modify the original
# Loligo CSV files.

