# Daily Reflection Decision Tree

## 📌 Problem Statement
This project implements a deterministic decision tree to guide users through a daily self-reflection process. Based on user inputs such as mood, productivity, and stress levels, the system provides meaningful feedback.

## 🧠 Approach
A rule-based decision tree was created using conditional (if-else) logic. The system asks three key questions:
- Mood (good/okay/bad)
- Productivity (high/medium/low)
- Stress (yes/no)

Based on the combination of these inputs, a predefined outcome is generated.

## 🌳 Decision Tree Logic
The logic follows a deterministic structure:
- Mood is the primary decision node
- Productivity and stress act as secondary conditions
- Each path leads to a fixed output

## ⚙️ Implementation
The system is implemented in Python using simple input/output and conditional statements. No machine learning model is used.

## 🚧 Guardrails Against AI Hallucination
- The logic is fully deterministic (no randomness or external API)
- Outputs are predefined and controlled
- All conditions are explicitly handled

## 📊 Outcome
The system provides clear and consistent feedback to users based on their daily reflection inputs.

## 🔗 How to Run
1. Run the Python file
2. Enter responses when prompted
3. View your reflection result
