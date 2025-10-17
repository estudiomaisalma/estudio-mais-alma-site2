from http.server import BaseHTTPRequestHandler
import json
import stripe
import os

stripe.api_key = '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'

class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        try:
            # Ler corpo da requisição
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            data = json.loads(post_data.decode('utf-8'))
            
            product = data.get('product', {})
            
            # Obter domínio da requisição
            domain = self.headers.get('Origin', 'https://estudiomaisalma.com.br')
            
            # Criar sessão Stripe
            session = stripe.checkout.Session.create(
                payment_method_types=['card'],
                line_items=[{
                    'price_data': {
                        'currency': 'brl',
                        'product_data': {
                            'name': product.get('name', 'Produto'),
                            'description': product.get('description', ''),
                        },
                        'unit_amount': int(product.get('price', 0) * 100),
                    },
                    'quantity': 1,
                }],
                mode='payment',
                success_url=f'{domain}/sucesso?session_id={{CHECKOUT_SESSION_ID}}',
                cancel_url=f'{domain}/cancelado',
            )
            
            # Responder com sessionId
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Access-Control-Allow-Methods', 'POST, OPTIONS')
            self.send_header('Access-Control-Allow-Headers', 'Content-Type')
            self.end_headers()
            
            response = json.dumps({'sessionId': session.id})
            self.wfile.write(response.encode('utf-8'))
            
        except Exception as e:
            self.send_response(400)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            error_response = json.dumps({'error': str(e)})
            self.wfile.write(error_response.encode('utf-8'))
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

