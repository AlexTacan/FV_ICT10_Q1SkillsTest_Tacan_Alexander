from pyscript import document, display

orderplace = "Place your order here!"#this is a string variable
menuh2 = "Menu:"#this is a string variable
customerform = "Customer Details:"#this is a string variable
menuitem1 = 100.00
menuitem2 = 90.00
menuitem3 = 85.00
menuitem4 = 75.00
menuitem5 = 70.00

display(orderplace, target="orderplace")#this connects the variable orderplace to the h1 tag in the html and then it displays it
display(menuh2, target="menuh2")#this connects the variable menulist to the h2 tag in the html and then it displays it


display(customerform, target="customerform")#this connects the variable customerform to the h2 tag in the html and then it displays it

def on_click(event):
    name = document.getElementById("name").value
    address = document.getElementById("address").value
    contactnumber = document.getElementById("contactnumber").value

    document.getElementById("string").textContent = ""

    # Get all checkboxes with class 'menuitem'
    checkboxes = document.querySelectorAll(".menuitem")
    total_cost = 0.0
    selected_items = []

    for checkbox in checkboxes:
        if checkbox.checked:
            price = float(checkbox.value)
            total_cost += price
            selected_items.append(checkbox.getAttribute("data-label"))  # optional: get item name

    info = (
        f"Information Sheet\n"
        f"-----------------\n"
        f"Name:\t{name}\n"
        f"Address:\t{address}\n"
        f"ContactNumber:\t{contactnumber}\n\n"
        f"Selected Items:\t{', '.join(selected_items)}\n"
        f"Total Cost:\t{total_cost:.2f}"
    )
    
    display(info, target="string")