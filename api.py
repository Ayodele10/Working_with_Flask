## Put and Delete-- HTTP verbs
## Working with API's-- JSON


from flask import Flask, jsonify, request


app = Flask(__name__)



#Data to be used in the To-do list

items = [
    {'id': 1, 'name': 'Item 1', 'description': 'This is item 1'},
    {'id': 2, 'name': 'Item 2', 'description': 'This is item 2'}
]


@app.route('/')
def home():
    return 'Welcome to the sample TO DO list App'


#GET: retrieve all the items
@app.route('/items', methods = ['GET'])
def get_items():
    return jsonify(items)



#GET: retrieve a SPECIFIC item by its ID
@app.route('/items/<int:item_id>', methods = ['GET'])
def get_item(item_id):
    item = next((item for item in items if item['id'] == item_id), None)
    if item is None:
        return jsonify({"Error: Item not found"})
    return jsonify(item)


#POST: create a new task
@app.route('/items', methods =['GET'])
def create_item():
    if not request.json or not 'name' in request.json:
        return jsonify({"Error: Item not found"})
    
    new_item = {
        'id' : items[-1]['id']+1 if items else 1 ,
        'name': request.json['name'],
        'description': f'This is item {'id'}'
    }

    items.append(new_item)
    return jsonify(new_item)



#PUT: Update an existing item
@app.route('/items/<int:item_id>', methods = ['PUT'])
def update_item(item_id):
     item = next((item for item in items if item['id']== item_id), None)
     if item is None:
         return jsonify("Error: Item not found")
     item['name'] = request.json.get('name', item['name']) 
     item['description'] = request.json.get('description', item['description'])
     return jsonify(item )




##DELETE: To delete existing items
@app.route('/items/<int:item_id>', methods = ['DELETE'])
def delete_item(item_id):
    global items # to modify the global items list

    item = next((item for item in items if item['id'] == item_id), None)
    if item is None:
        return jsonify("Error: Item not found"), 404
    
    items.remove(item)
    return jsonify({'Item deleted successfully'}), 200

'''
ALTERNATIVELY
@app.route('/items/<int:item_id>', methods = ['DELETE'])
def delete_item(item_id):
    global items
    items = [item for item in items if item['id'] != item_id]
    return jsonify({'Item deleted successfully'}), 200
'''



#Run the Flask app
if __name__ == '__main__':
    app.run(debug = True)
