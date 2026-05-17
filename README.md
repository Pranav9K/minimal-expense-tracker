# 📊 Expensify — Desktop Expense Tracker

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![CustomTkinter](https://img.shields.io/badge/UI-CustomTkinter-darkgreen.svg)](https://github.com/TomSchimansky/CustomTkinter)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-orange.svg)](https://matplotlib.org/)
[![JSON](https://img.shields.io/badge/Data_Storage-JSON-lightgrey.svg)](https://www.json.org/)

## 📖 Project Overview
**Expensify** is a sleek, standalone desktop expense management application built using modern GUI frameworks in Python. 

The application provides users with a private, secure multi-user platform to log expenses, categorize spending, and visualize financial habits instantly. Instead of relying on web-based trackers that compromise user data, Expensify persists files locally through robust JSON handling and integrates an interactive analytics board using embedded analytical charts.

## 🎯 Motivation
Managing everyday personal finances can feel tedious when using spreadsheets, while web applications often require invasive cloud syncs. This project serves as a lightweight, modern offline solution designed to deliver a premium user experience via a custom GUI, local structural query management, and direct backend data parsing.

## 🛠️ Tech Stack & Architecture
* **GUI Framework:** `CustomTkinter` (An advanced, modern UI wrapper extension for native Tkinter that implements custom window rendering and consistent dark themes).
* **Data Visualization:** `Matplotlib` (Used to calculate transactional frequencies over rolling timelines and generate responsive charts embedded smoothly via a `Tkinter Canvas` widget).
* **Local Persistence Engine:** Flat-file `JSON` storage handling tracking schemas for structural authentication and spending data.

## 🔐 Key Features

* **Multi-User Authentication System:** Secure local credential validation utilizing isolated storage configurations. New users can create structural accounts safely with input verification checks preventing duplicate handle entries.
* **Granular Financial Logging:** Track unique transactions by assigning explicit relational properties: Auto-incremented `ID`, `Username` anchor, `Date`, `Category` type (e.g., Food, Travel, Utilities), `Amount`, and customized `Descriptions`.
* **Dynamic Analytics Engine:** Processes historical data instantly using Pandas-style aggregation to calculate and plot a visual **Yearly Expenses Trend Line Chart** directly onto the user dashboard.
* **Modern Dark Theme UI:** Styled with a highly specialized cohesive color theme (`#2B2B2B`) and clean matching tick text to prevent visual eye-strain during data updates.