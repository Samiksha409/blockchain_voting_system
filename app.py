from flask import Flask, render_template, request, redirect, url_for
from blockchain import Blockchain

app = Flask(__name__)
blockchain = Blockchain()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/vote', methods=['GET', 'POST'])
def vote():
    if request.method == 'POST':
        voter_id = request.form['voter_id']
        candidate = request.form['candidate']
        blockchain.add_vote(voter_id, candidate)
        return redirect(url_for('vote_success'))
    return render_template('vote.html')

@app.route('/vote_success')
def vote_success():
    return "<h2>Vote submitted successfully!</h2><a href='/'>Go Home</a>"

@app.route('/mine')
def mine():
    previous_block = blockchain.get_previous_block()
    previous_proof = previous_block['proof']
    proof = blockchain.proof_of_work(previous_proof)
    previous_hash = blockchain.hash(previous_block)
    block = blockchain.create_block(proof, previous_hash)
    return render_template('admin.html', block=block)

@app.route('/chain')
def chain():
    return render_template('blockchain.html', chain=blockchain.chain)

if __name__ == '__main__':
    app.run(debug=True)
