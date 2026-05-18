from flask import Flask, jsonify, make_response, request
from db import carros

app = Flask(__name__)
app.config['JSON_SORT_KEYS'] = False


# GET - Listar carros
@app.route('/carros', methods=['GET'])
def get_carros():

    return make_response(
        jsonify(
            mensagem='Lista de carros',
            data=carros
        )
    )


# POST - Criar carro
@app.route('/carros', methods=['POST'])
def create_carro():

    novo_carro = request.json

    carros.append(novo_carro)

    return make_response(
        jsonify(
            mensagem='Carro cadastrado com sucesso',
            data=novo_carro
        ),
        201
    )


# PUT - Atualizar carro
@app.route('/carros/<int:id>', methods=['PUT'])
def update_carro(id):

    for carro in carros:

        if carro['id'] == id:

            carro.update(request.json)

            return make_response(
                jsonify(
                    mensagem='Carro atualizado com sucesso',
                    data=carro
                )
            )

    return make_response(
        jsonify(
            mensagem='Carro não encontrado'
        ),
        404
    )


# DELETE - Deletar carro
@app.route('/carros/<int:id>', methods=['DELETE'])
def delete_carro(id):

    for carro in carros:

        if carro['id'] == id:

            carros.remove(carro)

            return make_response(
                jsonify(
                    mensagem='Carro deletado com sucesso'
                )
            )

    return make_response(
        jsonify(
            mensagem='Carro não encontrado'
        ),
        404
    )


app.run(debug=True)