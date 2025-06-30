import utils.net
import utils.clients
import utils.http_session
import utils.transport
import utils.session
from app import ai_server

app = ai_server()

if __name__ == '__main__':
    app.run(debug=True, port=5000)
