import re

text = """B) Oil and water 
C) Salt and water 
D) Iron filings and sulfur 
Answer: C) Salt and water 
7. What is the molar mass of carbon dioxide (CO₂ )?
A) 16 g/mol 
B) 28 g/mol 
C) 32 g/mol 
D) 44 g/mol 
Answer: D) 44 g/mol 
"""

pattern = r"^Answer:\s*(.*)$"
regex = re.compile(pattern, re.MULTILINE)

matches = regex.findall(text)
print(matches)
