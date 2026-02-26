**Student Record Management System (JSON Version)**

Project Description:

The Student Record Management System is a Python-based console application that allows users to manage student records efficiently.

The program stores student data permanently using a JSON file (students.json), so records are not lost after closing the program.

- **Features**

1. Add new student

2. View all students

3. Search student by roll number

4. Calculate average marks

5. Automatic JSON file storage

- **Data Storage**

All student records are stored in:

```students.json```

Example JSON Structure:
````
[
    {
        "roll_number": 1,
        "name": "Divya",
        "marks": {
            "Math": 90,
            "Science": 85,
            "English": 88
        }
    }
]

````

- **How It Works**

1. When the program starts, it loads data from students.json.

2. If the file does not exist, it creates a new one automatically.

3. When a student is added, data is saved immediately to JSON.

4. The program runs continuously until the user selects Exit.

- **How to Run**

1. Make sure Python is installed.

2. Save the program file (example: std_JSON.py)

- **Run the command:**

```python std_JSON.py```
