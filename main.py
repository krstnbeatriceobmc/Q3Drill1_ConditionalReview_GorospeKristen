from pyscript import document

def Weather(event):
    temp_input = document.getElementById("temperature").value

    if temp_input == "": 
        document.getElementById("result").innerText = "Please enter a temperature."
    else:
        temperature = float(temp_input)

        if temperature < 0:
            result = "It's freezing!" # Below 0°C
        elif temperature <= 10:
            result = "It's cold!" # 0°C to 10°C
        elif temperature <= 20:
            result = "It's cool!" # 11°C to 20°C
        elif temperature <= 25:
            result = "It's warm!" # 21°C to 25°C
        elif temperature <= 30:
            result = "It's hot!" # 26°C to 30°C
        elif temperature <= 35:
            result = "It's scorching hot!" # 31°C to 35°C
        else:
            result = "It's extremely hot!" # Above 35°C

        document.getElementById("result").innerText = result