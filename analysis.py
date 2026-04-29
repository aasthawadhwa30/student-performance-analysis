import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression

# ---------------- LOAD DATA ----------------
data = pd.read_excel(r"C:\Users\Kritika\Downloads\student_data.xlsx")
data.columns = data.columns.str.strip()

print("Columns:", data.columns)

# ---------------- CLEANING ----------------
def clean_hours(x):
    try:
        x = str(x).lower()
        if '2-3' in x: return 2.5
        if '3-4' in x: return 3.5
        if '1-2' in x: return 1.5
        if 'half' in x: return 0.5
        return float(x.split()[0])
    except:
        return None

data['study_hours'] = data['How many hours do you study daily?'].apply(clean_hours)

def clean_marks(x):
    try:
        x = str(x).lower()
        if 'no' in x or 'not' in x or 'result' in x:
            return None
        x = x.replace('%','').replace('percent','')
        value = float(x.split()[0])
        if value < 20:
            return None
        return value
    except:
        return None

data['marks'] = data['What were your MST - 1 marks (%) in current semester?'].apply(clean_marks)

def clean_attendance(x):
    try:
        x = str(x).replace('%','')
        if '-' in x:
            a,b = x.split('-')
            return (float(a)+float(b))/2
        return float(x)
    except:
        return None

data['attendance'] = data['What is your attendance percentage?'].apply(clean_attendance)

# ---------------- REMOVE MISSING ----------------
data = data.dropna(subset=['study_hours','marks','attendance'])

print("\nRows:", len(data))

# ---------------- DESCRIPTIVE ----------------
print("\nAverage Study Hours:", data['study_hours'].mean())
print("Average Marks:", data['marks'].mean())

print("\n=== STATISTICAL SUMMARY ===")
print(data[['study_hours','marks','attendance']].describe())

# ---------------- CORRELATION ----------------
print("\n=== CORRELATION MATRIX ===")
corr = data[['study_hours','marks','attendance']].corr()
print(corr)

# ---------------- REGRESSION ----------------
X = data[['study_hours']]
y = data['marks']

model = LinearRegression()
model.fit(X, y)

print("\n=== REGRESSION ===")
print("Coefficient:", model.coef_)
print("Intercept:", model.intercept_)

# ---------------- GRAPHS (AT END) ----------------

# Scatter plot
plt.scatter(data['study_hours'], data['marks'])
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Study Hours vs Marks")
plt.show()

# Attendance plot
plt.scatter(data['attendance'], data['marks'])
plt.xlabel("Attendance")
plt.ylabel("Marks")
plt.title("Attendance vs Marks")
plt.show()

# Heatmap
sns.heatmap(corr, annot=True)
plt.title("Correlation Matrix")
plt.show()

# Reasons graph
data['If your marks decreased, what is the main reason?'].value_counts().plot(kind='bar')
plt.title("Reasons for Low Performance")
plt.show()