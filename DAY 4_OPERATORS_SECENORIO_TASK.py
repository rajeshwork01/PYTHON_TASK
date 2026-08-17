#Task 1

# An ETL Tester needs to verify whether all records extracted from the source have been 
#successfully loaded into the target. 
#You are given the source record count and target record count. 
#Calculate whether the source and target record counts are equal. 
#Input 
#Source Count: 10000 
#Target Count: 10000 
#Expected Output 
#Validation Result: True

source_count = 10000
target_count = 10000

validation_result = source_count == target_count

print("Validation Result:", validation_result)

#Task 2

#An ETL process extracted 15,000 records from the source, but only 14,850 records were loaded 
#into the target. 
#Calculate the number of records missing from the target. 
#Input 
#Source Count: 15000 
#Target Count: 14850 
#Expected Output 
#Missing Records: 150

Source_Count = 15000 
Target_Count = 14850 
a = Source_Count
b = Target_Count

Missing_Target = a - b

print("Missing Target:", Missing_Target)

#Task 3

#An ETL Tester wants to automatically determine whether a test case has passed. 
#The test should PASS only when: 
#• Source count equals target count. 
#Otherwise, it should FAIL. 
#Input 
#Source Count: 5000 
#Target Count: 5000 
#Expected Output 
#ETL Test Result: PASS

Source_Count = 5000 
Target_Count = 5000 

if Source_Count == Target_Count:
    print("ETL Test Result: PASS")
else:
    PRINT("ETL Test Result: FAIL")


# Task 4 

#An ETL Tester validates a daily load using three conditions: 
#• Source count must equal target count. 
#• Duplicate count must be 0. 
#• NULL count must be 0. 
#The validation should return True only when all three conditions are satisfied. 
#Input 
#Source Count: 10000 
#Target Count: 10000 
#Duplicate Count: 0 
#NULL Count: 0 
#Expected Output 
#Validation Result: True

source_count = 10000
target_count = 10000
duplicate_count = 0
null_count = 0

validation_result = (
source_count == target_count
and duplicate_count == 0
and null_count == 0)

print("Validation Result:", validation_result)

# TASK 5

#An ETL validation should pass only when the source and target counts are equal. 
#The following data is received: 
#Source Count: 8500 
#Target Count: 8200 
#Determine the validation result. 
#Expected Output 
#Validation Result: False 

Source_Count = 8500 
Target_Count = 8200 

validation_result = Source_Count == Target_Count

print("Validation Result:", validation_result)

# Task 6

#The target table must contain the following columns: 
#customer_id 
#customer_name 
#email 
#salary 
#Check whether the required column customer_id exists in the list of target columns. 
#Input 
#Target Columns: 
#customer_id 
#customer_name 
#email 
#salary 
#Expected Output 
#customer_id exists: True
