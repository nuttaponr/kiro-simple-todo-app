from flask import Flask, render_template, request, redirect, jsonify

app = Flask(__name__)
tasks = []
task_id = 0

@app.route('/')
def index():
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['POST'])
def add_task():
    global task_id
    title = request.form.get('title', '').strip()
    if title:
        task_id += 1
        tasks.append({'id': task_id, 'title': title, 'completed': False})
    return redirect('/')

@app.route('/complete/<int:id>', methods=['POST'])
def complete_task(id):
    for task in tasks:
        if task['id'] == id:
            task['completed'] = not task['completed']
            break
    return redirect('/')

@app.route('/delete/<int:id>', methods=['POST'])
def delete_task(id):
    global tasks
    tasks = [t for t in tasks if t['id'] != id]
    return redirect('/')

@app.route('/health')
def health():
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
