# Import 'document' from PyScript
# This allows Python to access and control HTML elements (like JavaScript)
from pyscript import document


# Dictionary that stores all club information
# Each key (e.g., "Cooking Club") is the club name
# Each value is another dictionary containing details about that club
clubs = {
    "Cooking Club": {
        "name": "Cooking Club",                     # Official name of the club
        "description": "A club for students who enjoy cooking food",  # Short explanation
        "meeting_time": "Wednesday, 3:30–5:00 PM",  # When the club meets
        "location": "Room 405",                     # Where meetings are held
        "moderator": "Ms. Lanuza",                  # Teacher in charge of the club
        "members": 20,                              # Number of members
        "color": "#dc3545"                          # Red color for Cooking Club design
    },

    "Science Club": {
        "name": "Science Club",
        "description": "A club focused on science experiments and learning.",
        "meeting_time": "Friday, 4:00–5:30 PM",
        "location": "Science Lab",
        "moderator": "Ms. Hernandez",
        "members": 28,
        "color": "#198754"                          # Green color for Science Club design
    },

    "Art Club": {
        "name": "Art Club",
        "description": "A club for students who love drawing and painting.",
        "meeting_time": "Monday, 3:00–4:30 PM",
        "location": "Art Room",
        "moderator": "Mr. Cruz",
        "members": 15,
        "color": "#6f42c1"                          # Purple color for Art Club design
    }
}


# This function runs when the button is clicked
# The 'event' parameter is automatically passed by PyScript
def show_club(event):

    # Get the HTML element where the club info will be displayed
    output = document.getElementById("output")

    # Clear any previous content so results don't stack
    output.innerHTML = ""

    # Get the selected value from the dropdown menu
    selected = document.getElementById("clubSelect").value

    # If no club is selected, show an error message
    if selected == "":
        output.innerHTML = "<p class='text-danger'>Please select a club.</p>"
        return  # Stop the function here

    # Get the dictionary of the selected club
    club = clubs[selected]

    # Display the club information using HTML
    # f-string allows us to insert Python values into the HTML
    output.innerHTML = f"""
    <div class="card p-4 club-card shadow-sm"
         style="border-left-color: {club['color']}">
        
        <!-- Club name styled using its assigned color -->
        <h4 style="color: {club['color']}">{club['name']}</h4>

        <!-- Display all club details -->
        <p><strong>Description:</strong> {club['description']}</p>
        <p><strong>Meeting Time:</strong> {club['meeting_time']}</p>
        <p><strong>Location:</strong> {club['location']}</p>
        <p><strong>Club Moderator:</strong> {club['moderator']}</p>
        <p><strong>Number of Members:</strong> {club['members']}</p>
    </div>
    """

