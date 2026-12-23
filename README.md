# User Profile Card Generator

## About the Project
The User Profile Card Generator is a web application developed using Python Flask, HTML, CSS and JavaScript.

Users can enter their name, bio and image URL. The application sends the information to the Flask backend using a POST request. The backend validates the information and returns a JSON response. A profile card is then generated using the returned data.

## Technologies Used
- Python
- Flask
- HTML
- CSS
- JavaScript

## Features
- User profile form with name, bio and image URL.
- Backend validation of required fields.
- Bio length validation (maximum 200 characters).
- Image URL must start with HTTPS.
- Profile card generated from the server response.
- HTML input displayed safely as plain text.
- Clear error messages for invalid input.

## Installation and Setup

1. Install Python.
2. Install Flask:

   `pip install flask`

3. Download or clone this repository.
4. Open the project folder in VS Code.
5. Run the application:

   `python app.py`

6. Open your browser and visit:

   `http://127.0.0.1:5000/`

## Project Files
- `app.py` – Flask backend.
- `index.html` – User form and JavaScript.
- `style.css` – Page styling.
- `README.md` – Project documentation.

## Screenshots

### Valid Submission
![Valid Submission](screenshots/valid.png)

### Invalid Submission
![Invalid Submission](screenshots/invalid.png)