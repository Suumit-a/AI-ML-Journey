monthConversions = {
    "Jan": "January",
    "Feb": "February",
    "Mar": "March",
    "Apr": "April",
    "May": "May",
    "Jun": "June",
    "Jul": "July",
    "Aug": "Augest",
    "sep": "september",
    "oct": "October",
    "Nov": "Novermber",
    "Dec": "December"
}


print(monthConversions["Nov"])
print(monthConversions["Mar"])
print(monthConversions.get ("lov" , "Not  vailid key"))
print(monthConversions["Aug"])