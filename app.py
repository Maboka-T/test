from flask import Flask, render_template, request, redirect, url_for
import mysql.connector
import matplotlib.pyplot as plt
import os
import pandas as pd



app = Flask(__name__)
    
# db = mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="",
#     database="apple"
# )

# cursor = db.cursor()


@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == "POST":
        name = request.form.get('name')
        surname = request.form.get('surname')


        # cursor.execute("INSERT INTO students (name, surname) VALUES (%s, %s)",
        #     (name, surname) )
        # db.commit()
        

        


    return render_template("register.html")

   



# from flask import Flask, render_template
# import pandas as pd
# import matplotlib.pyplot as plt
# import os





@app.route('/')

def graph():
    
    df = pd.read_csv("Apple_data.csv")
    x = df["Year1_kWh"]
    y = df["Purchase_Year"]
    
    plt.figure(figsize=(6,4))
    plt.plot(x,y, marker='o', linestyle='-')
    plt.title("Electricity Usage vs CO2 Emissions")
    plt.xlabel("Year 1 kWH")
    plt.ylabel("Year 3 CO2e")

    img_path = os.path.join("static", "graph.png")
    plt.savefig(img_path)
    plt.close()

    # Render HTML page with graph
    return render_template("analysis.html", graph_image="graph.png")

if __name__ == "__main__":
    app.run(debug=True)



