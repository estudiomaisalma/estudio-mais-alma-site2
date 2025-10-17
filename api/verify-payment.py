from http.server import BaseHTTPRequestHandler
import json
import stripe

stripe.api_key = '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'

class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        try:
            # Ler corpo da requisição
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            data = json.loads(post_data.decode('utf-8'))
            
            session_id = data.get('session_id')
            
            # Recuperar sessão Stripe
            session = stripe.checkout.Session.retrieve(session_id)
            
            # Responder com dados da sessão
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Access-Control-Allow-Methods', 'POST, OPTIONS')
            self.send_header('Access-Control-Allow-Headers', 'Content-Type')
            self.end_headers()
            
            response = json.dumps({
                'status': session.payment_status,
                'amount': session.amount_total / 100,
                'currency': session.currency.upper(),
                'customer_email': session.customer_details.email if session.customer_details else None,
            })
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

