# 🎨 The Filter Forge: AI-Enhanced Image Editor

## 🚀 Project Overview

The Filter Forge is a modern, responsive web application built with **Streamlit** and **Python** for image processing. It allows users to upload photos or use their camera, apply a diverse set of filters—from classic enhancements to advanced, **one-click AI background removal**—and download the processed result.

This project demonstrates proficiency in building and styling full-stack Python applications, managing application state, and integrating machine learning libraries for a professional user experience.

---

## ✨ Key Features

* **AI Background Removal:** Integrates the **`rembg`** library to provide an advanced, one-click solution for isolating subjects and removing backgrounds.
* **Interactive Comparison:** Features a side-by-side **Comparison Slider** to instantly visualize the "Original" versus the "Filtered" image output.
* **Dual Input Modes:** Supports both traditional **File Uploads** (`.jpg`, `.png`) and real-time **Camera Input** for live photo editing.
* **Custom Dark Theme:** The application is styled with custom **HTML/CSS** to implement a sleek, pastel-on-black dark mode for better user engagement.
* **Image Enhancements:** Offers adjustable controls for Contrast and Brightness, alongside classic filters (Grayscale, Sharpen, Blur, Find Edges).
* **Download Functionality:** Provides an immediate download button for the final processed image.

---

## 🛠️ Technology Stack

| Category | Technology | Role in Project |
| :--- | :--- | :--- |
| **Framework** | **Streamlit** | Building the entire interactive web application and UI. |
| **Core Language** | **Python 3** | All backend logic, scripting, and state management. |
| **AI Integration** | **`rembg`** | Providing the deep learning model for background removal. |
| **Image Processing** | **Pillow (PIL)** | Handling all standard filters and image manipulations. |
| **UI Component** | `streamlit-image-comparison` | The custom slider component for visual feedback. |

---

## ⚙️ Installation and Setup

### Prerequisites

* Python 3.7+
* `pip` (Python package installer)

### Steps to Run Locally

1.  **Clone the Repository:**
    ```bash
    git clone [https://github.com/your-username/The-Filter-Forge.git](https://github.com/your-username/The-Filter-Forge.git)
    cd The-Filter-Forge
    ```

2.  **Install Dependencies:** All required libraries are listed in `requirements.txt`.
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the Application:**
    ```bash
    streamlit run main.py
    ```
    The app will open automatically in your browser at `http://localhost:8501`.

---

## 📸 Demo and Screenshots

*(***NOTE:*** If you deploy your app online, include a link here.)*

**🔗 Live Demo:** [INSERT LINK TO YOUR DEPLOYED STREAMLIT APP HERE]

| Interactive Comparison Slider | AI-Powered Background Removal |
| :---: | :---: |
| **[INSERT SCREENSHOT 1: Showing Original and Filtered side-by-side]** | **[INSERT SCREENSHOT 2: Showing the result of the "Remove Background" filter]** |

---

## 🙋 Contact

Developed by Aashna Mitesh Lalka

* **GitHub:** [(https://github.com/aashuu1403)]
* **LinkedIn:** [(https://www.linkedin.com/in/aashna-mitesh-lalka-64709b28b/)]