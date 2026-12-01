from flask_restx import Namespace,Resource 


order_namespace = Namespace('orders', description='A namespace for orders')

@order_namespace.route('/orders')
class OrderGetCreate(Resource):

    def get(self):
        """
        Get all orders
        """
        pass

    def post(self):
        """
        place a new order 
        """
        pass

@order_namespace.route('/order/<int:order_id>') 

class GetUpdateDelete(Resource):

    def get(self, order_id):
        """
        Retrieve an order by ID
        """
        pass

    def put(self, order_id):
        """
        Update an order by ID
        """
        pass

    def delete(self, order_id):
        """
        Delete an order by ID
        """
        pass