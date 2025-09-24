from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import requests
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'

# API configuration
API_BASE_URL = os.getenv('API_BASE_URL', 'http://localhost:8000')

class ProductAPI:
    def __init__(self, base_url):
        self.base_url = base_url
    
    def get_all_products(self, page=1, limit=10):
        try:
            response = requests.get(f"{self.base_url}/products", params={"page": page, "limit": limit})
            response.raise_for_status()
            data = response.json()
            # Handle new response format
            if data.get('status') == 200:
                return data.get('data', []), data.get('pagination', {})
            else:
                print(f"API Error: {data.get('message', 'Unknown error')}")
                return [], {}
        except requests.exceptions.RequestException as e:
            print(f"Error fetching products: {e}")
            return [], {}
    
    def get_product(self, product_id):
        try:
            response = requests.get(f"{self.base_url}/products/{product_id}")
            response.raise_for_status()
            data = response.json()
            if data.get('status') == 200:
                return data.get('data')
            else:
                print(f"API Error: {data.get('message', 'Unknown error')}")
                return None
        except requests.exceptions.RequestException as e:
            print(f"Error fetching product {product_id}: {e}")
            return None
    
    def create_product(self, data):
        try:
            response = requests.post(f"{self.base_url}/products", json=data)
            response.raise_for_status()
            result = response.json()
            if result.get('status') in [200, 201]:
                return result.get('data')
            else:
                print(f"API Error: {result.get('message', 'Unknown error')}")
                return None
        except requests.exceptions.RequestException as e:
            print(f"Error creating product: {e}")
            return None
    
    def update_product(self, product_id, data):
        try:
            response = requests.put(f"{self.base_url}/products/{product_id}", json=data)
            response.raise_for_status()
            result = response.json()
            if result.get('status') == 200:
                return result.get('data')
            else:
                print(f"API Error: {result.get('message', 'Unknown error')}")
                return None
        except requests.exceptions.RequestException as e:
            print(f"Error updating product {product_id}: {e}")
            return None
    
    def delete_product(self, product_id):
        try:
            response = requests.delete(f"{self.base_url}/products/{product_id}")
            response.raise_for_status()
            result = response.json()
            if result.get('status') == 200:
                return True
            else:
                print(f"API Error: {result.get('message', 'Unknown error')}")
                return False
        except requests.exceptions.RequestException as e:
            print(f"Error deleting product {product_id}: {e}")
            return False

# Initialize API client
api = ProductAPI(API_BASE_URL)

@app.route('/')
def index():
    page = request.args.get('page', 1, type=int)
    limit = request.args.get('limit', 10, type=int)
    products, pagination = api.get_all_products(page, limit)
    return render_template('index.html', products=products, pagination=pagination)

@app.route('/products/new', methods=['GET', 'POST'])
def new_product():
    if request.method == 'POST':
        data = {
            'name': request.form['name'],
            'price': float(request.form['price']),
            'quantity': int(request.form['quantity'])
        }
        
        result = api.create_product(data)
        if result:
            flash('Produk berhasil ditambahkan!', 'success')
            return redirect(url_for('index'))
        else:
            flash('Gagal menambahkan produk!', 'error')
    
    return render_template('product_form.html', product=None)

@app.route('/products/<int:product_id>/edit', methods=['GET', 'POST'])
def edit_product(product_id):
    if request.method == 'POST':
        data = {
            'name': request.form['name'],
            'price': float(request.form['price']),
            'quantity': int(request.form['quantity'])
        }
        
        result = api.update_product(product_id, data)
        if result:
            flash('Produk berhasil diperbarui!', 'success')
            return redirect(url_for('index'))
        else:
            flash('Gagal memperbarui produk!', 'error')
    
    product = api.get_product(product_id)
    if not product:
        flash('Produk tidak ditemukan!', 'error')
        return redirect(url_for('index'))
    
    return render_template('product_form.html', product=product)

@app.route('/products/<int:product_id>/delete', methods=['POST'])
def delete_product(product_id):
    result = api.delete_product(product_id)
    if result:
        flash('Produk berhasil dihapus!', 'success')
    else:
        flash('Gagal menghapus produk!', 'error')
    
    return redirect(url_for('index'))

@app.route('/api/products')
def api_products():
    products = api.get_all_products()
    return jsonify(products)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)


