from flask import Blueprint, jsonify, request

# Initialize the Blueprint
products_bp = Blueprint('products', __name__)

# Example route to get all products
@products_bp.route('/products', methods=['GET'])
def get_products():
    return jsonify({'message': 'List of products'})

# Add more routes as needed