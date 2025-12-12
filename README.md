<h1 align="center">Fruit Classifier Demo App</h1>
<h3 align="center">By Ariel Hernandez</h1>

This project classifies images of different fruits using an easy-to-understand machine learning model called a Convolutional Neural Network (CNN). In simple terms, the model learns to spot useful patterns in pictures — like shapes, colors, and textures — so it can tell apples, bananas, mangoes, oranges, and pineapples apart. CNNs are commonly used for working with images because they often give good results with little extra setup.

<h3> Fruit Classifier Dataset 📂 </h3>

The dataset was created from scratch and is split into two folders: train and test. Each folder contains five labeled classes:

- 🍎 Apple  
- 🍌 Banana  
- 🥭 Mango  
- 🍊 Orange  
- 🍍 Pineapple  

Files are organized in folder: 
1. Data/test 
2. Data/train for easy loading.

----
<h3> How to use the project ▶️ </h3>

1. Install **Python 3.13.2** for the correct operating system to prevent package installation dependency problems.
   
   - **Windows**: https://www.python.org/ftp/python/3.13.2/python-3.13.2-amd64.exe
   - **MacOS**: https://www.python.org/ftp/python/3.13.2/python-3.13.2-macos11.pkg

2. Install **Git Bash** for **Version Control** and having **Bash** commmand available:
    - **Windows**: https://github.com/git-for-windows/git/releases/download/v2.52.0.windows.1/Git-2.52.0-64-bit.exe
   - **MacOS**: https://git-scm.com/install/mac
3. Install **Pip** for your machine:
   ```
   python -m ensurepip --upgrade
   ```
4. Installing the required softwares (will take a while):
    ```
    pip install -r requirements.txt
    ```
5. Cloning the repository:
    ```
    git clone https://github.com/ArielHenrnan2003/Fruit-Classifier.git
    ```
5. Create and activate a virtual environment.
   
   - **Windows**: source venv/bin/activate

   - **MacOS**: venv\Scripts\activate
6. Change the directory:
    ```
    cd Fruit-Classifier
    ```
7. Run the web app:
    ```
    streamlit run app.py
    ```
8.  To close the app from the terminal, press Ctrl+C.

----
<h4> Gif image demoing the app classifying apple </h4>

![](fruit-classifier-demo.gif)
