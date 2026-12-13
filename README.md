# Daily-Habit-Tracker

Many people want to build good daily habits, but they may forget to follow them consistently. It can also be difficult to remember which activities are completed and which are still pending. Without tracking, users may not clearly understand how regularly they are working towards their goals. The objective of this project is to develop a Daily Habit Tracker using Python and Streamlit that helps users record their daily activities and monitor their progress through a simple, interactive web application.

The application is developed using Python and Streamlit. It organizes activities into different categories such as Drink Water, Exercise, Study, Healthy Lifestyle, Healthy Food, Productivity and Personal Care. Each category contains smaller activities that users can select using checkboxes. The application allows users to mark their completed activities and submit their daily progress.

When users click the Submit My Progress button, the application automatically counts the completed and remaining activities. It calculates the total number of activities and the completion percentage. A progress bar displays the user's daily progress, along with motivational messages based on their completion status. When all activities are completed, a success message with balloons is displayed.

The project uses Python concepts such as dictionaries, lists, nested loops, conditions and basic calculations. The main habit categories and their sub-activities are stored using a dictionary, where each category acts as a key and its activities are stored as a list of values. Streamlit is used to create the interactive user interface with checkboxes, buttons, progress bars and messages.

To run the project, install the required library using `pip install streamlit` and start the application using `streamlit run main.py`. In the future, the project can be extended by saving daily habit records, adding weekly and monthly progress charts, setting reminders and creating individual user profiles.

Developed by G. VijayaLaxmi, Innomatics Research Labs.
