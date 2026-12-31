# Habit Boxes 2027

A visual habit tracker: one to eight boxes for areas of life, custom
frequencies, a full-year dot grid of days done and missed, and a different
moving background each day.

## Use it

- **Online:** https://habit-boxes-2027.streamlit.app
- **Windows app:** download [habit-boxes-2027-windows.zip](https://github.com/4charan4/habit-boxes-2027/releases/latest/download/habit-boxes-2027-windows.zip), choose Extract All, then double-click **Install Habit Boxes**. Windows may warn about an unknown publisher. The scripts are plain text, so you can read them first.
- **Any computer, no install:** download [habit_boxes.html](habit_boxes.html) and open it in a browser. Keep the file in one place, because moving it can hide saved habits.

## Run it on your computer

    pip install -r requirements.txt
    streamlit run app.py

## Put it online for anyone (free)

1. Create a GitHub repository and upload everything in this folder,
   including the `.streamlit` folder.
2. Go to https://share.streamlit.io, sign in with GitHub and choose
   **Create app**.
3. Pick the repository, set the main file to `app.py`, and deploy.
4. In the app's sharing settings, make it public, then share the link.

## Where habits are saved

In each visitor's own browser. Nobody else, including whoever hosts the app,
can see them. That also means they do not follow a person to another device
or browser, and clearing site data erases them. **Save a backup** and
**Restore a backup** at the bottom of the page move or protect them.
