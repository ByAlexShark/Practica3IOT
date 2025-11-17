#include <WiFi.h>
#include <PubSubClient.h>
#include <WiFiClientSecure.h>

class WiFiConnection {
public:
    WiFiConnection(const char* ssid, const char* password) {
        this->ssid = ssid;
        this->password = password;
    }

    void connect() {
        Serial.begin(115200);
        WiFi.begin(ssid, password);
        while (WiFi.status() != WL_CONNECTED) {
            delay(500);
            Serial.print(".");
        }
        Serial.println("Conectado a WiFi");
    }

    String getIPAddress() {
        return WiFi.localIP().toString();
    }

private:
    const char* ssid;
    const char* password;
};

class IoTClient {
public:
    IoTClient(const char* endpoint, const char* clientId, const char* certificate, const char* privateKey, const char* rootCA) {
        this->endpoint = endpoint;
        this->clientId = clientId;
        this->certificate = certificate;
        this->privateKey = privateKey;
        this->rootCA = rootCA;
    }

    void setup() {
        espClient.setCertificate(certificate);
        espClient.setPrivateKey(privateKey);
        espClient.setCACert(rootCA);

        client.setServer(endpoint, 8883);
        client.setCallback(callback);
    }

    void connect() {
        while (!client.connected()) {
            Serial.print("Intentando conectar...");
            if (client.connect(clientId)) {
                Serial.println("Conectado a AWS IoT");
                client.subscribe("$aws/things/TU_THING_NAME/shadow/update");
            } else {
                Serial.print("Error: ");
                Serial.println(client.state());
                delay(5000);
            }
        }
    }

    void loop() {
        if (!client.connected()) {
            reconnect();
        }
        client.loop();
    }

    void publishMessage(const char* topic, const char* message) {
        client.publish(topic, message);
    }

private:
    WiFiClientSecure espClient;
    PubSubClient client{espClient};
    const char* endpoint;
    const char* clientId;
    const char* certificate;
    const char* privateKey;
    const char* rootCA;

    void reconnect() {
        while (!client.connected()) {
            Serial.print("Reconectando...");
            if (client.connect(clientId)) {
                Serial.println("Reconectado a AWS IoT");
                client.subscribe("$aws/things/TU_THING_NAME/shadow/update");
            } else {
                Serial.print("Error, reconectando en 5 segundos...");
                delay(5000);
            }
        }
    }

    static void callback(char* topic, byte* payload, unsigned int length) {
        Serial.print("Mensaje recibido: ");
        for (unsigned int i = 0; i < length; i++) {
            Serial.print((char)payload[i]);
        }
        Serial.println();
    }
};

class RiegoSystem {
public:
    RiegoSystem(WiFiConnection& wifi, IoTClient& iotClient) : wifiConnection(wifi), iotClient(iotClient) {}

    void setup() {
        wifiConnection.connect();
        iotClient.setup();
    }

    void loop() {
        iotClient.loop();
    }

    void sendMessage(const char* topic, const char* message) {
        iotClient.publishMessage(topic, message);
    }

private:
    WiFiConnection& wifiConnection;
    IoTClient& iotClient;
};

WiFiConnection wifi("TU_SSID", "TU_CONTRASEÑA");
IoTClient iot("YOUR_AWS_IOT_ENDPOINT", "esp32_client", "/path/to/certificate.pem.crt", "/path/to/private.pem.key", "/path/to/AmazonRootCA1.pem");
RiegoSystem riegoSystem(wifi, iot);

void setup() {
    riegoSystem.setup();
}

void loop() {
    riegoSystem.loop();
}