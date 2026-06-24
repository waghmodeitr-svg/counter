from flask import Flask,render_template,request
app=Flask(__name__,template_folder='htmlpage')


todoList=[]

@app.route('/')
def index():
    return render_template("counter.html")

@app.route('/app',methods=['POST'])
def add():
    formdata=request.form
    todo=formdata.get('todo')
    des=formdata.get('des')
    tododict={

    "todo":todo,
    "des":des
    }
    todoList.append(tododict)
    return render_template('counter.html',todos=todoList)
if __name__=='__main__':
    app.run(host='127.0.0.1',port=8000,debug=True)
