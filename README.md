# friendly.deft.work

A [Docker](http://docker.com) file to build [friendly.deft.work](https://github.com/friendly.deft.work).

> Be aware! You should carefully read the usage documentation of every tool!

## Details

| Website | GitHub | Docker Hub |
| --- | --- | --- |
| [Deft.Work my personal blog](https://deft.work) | [friendly.deft.work](https://github.com/elswork/friendly.deft.work) | [friendly.deft.work](https://hub.docker.com/r/elswork/friendly.deft.work) |

| Docker Pulls | Docker Stars | Size | Sponsors |
| --- | --- | --- | --- |
| [![Docker pulls](https://img.shields.io/docker/pulls/elswork/friendly.deft.work.svg)](https://hub.docker.com/r/elswork/friendly.deft.work "friendly.deft.work on Docker Hub") | [![Docker stars](https://img.shields.io/docker/stars/elswork/friendly.deft.work.svg)](https://hub.docker.com/r/elswork/friendly.deft.work "friendly.deft.work on Docker Hub") | [![Docker Image size](https://img.shields.io/docker/image-size/elswork/friendly.deft.work)](https://hub.docker.com/r/elswork/friendly.deft.work "friendly.deft.work on Docker Hub") | [![GitHub Sponsors](https://img.shields.io/github/sponsors/elswork)](https://github.com/sponsors/elswork "Sponsor me!") |

## Compatible Architectures

This image has been builded using [buildx](https://docs.docker.com/buildx/working-with-buildx/) for these architectures: 
- amd64 arm64 ppc64le s390x 386 arm/v7 arm/v6

## Getting Started

This guide will walk you through setting up and running the automated calling application.

### Prerequisites

Before you begin, ensure you have the following installed:

*   **Python 3.8+**
*   **Docker** and **Docker Compose**
*   **ngrok** (for exposing your local server to Twilio)
*   **Twilio Account:** You'll need an Account SID, Auth Token, and a Twilio Phone Number.
*   **Google Gemini API Key:** Obtain this from Google AI Studio.

### Project Setup

1.  **Clone the repository:**
    ```bash
    git clone <repository_url>
    cd friendly.deft.work
    ```
    (Assuming this is a new project, if not, skip this step)

2.  **Create and configure your `.env` file:**
    Copy the example environment file and fill in your credentials:
    ```bash
    cp .env.example .env
    ```
    Edit the `.env` file with your actual Twilio and Gemini API keys, and your Twilio phone number:
    ```ini
    TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
    TWILIO_AUTH_TOKEN=your_auth_token
    TWILIO_PHONE_NUMBER=+15017122661
    GEMINI_API_KEY=your_gemini_api_key
    NGROK_URL=https://your-ngrok-url.ngrok-free.dev # This will be updated later
    ```

### Running the Application with Docker

1.  **Build the Docker image:**
    ```bash
    docker-compose build
    ```

2.  **Run the Docker container:**
    ```bash
    docker-compose up -d
    ```
    This will start your Flask application in a Docker container, listening on port `5000`.

3.  **Expose your local server with ngrok:**
    Open a **new terminal** and start ngrok to create a public URL for your Flask app:
    ```bash
    ngrok http 5000
    ```
    Copy the public `https://` URL provided by ngrok.

4.  **Update `NGROK_URL` in `.env`:**
    Edit your `.env` file and update the `NGROK_URL` variable with the new ngrok URL you just copied.

5.  **Restart the Docker container (to load new NGROK_URL):**
    ```bash
    docker-compose restart
    ```

### Making a Call

1.  **Install Python dependencies for the `make_call.py` script (on your host machine):**
    ```bash
    pip install python-dotenv twilio
    ```

2.  **Initiate an outbound call:**
    Run the `make_call.py` script and enter the phone number you wish to call (including the country code, e.g., `+34XXXXXXXXX`):
    ```bash
    python3 make_call.py
    ```

### Testing the Interaction

*   When the call connects, you should hear a welcome message.
*   After the prompt, speak your query or feedback.
*   The application will send your speech to the Gemini API, and then speak back both your transcribed input and Gemini's response.

## Funding and Donations

**[Sponsor me!](https://github.com/sponsors/elswork) Together we will be unstoppable.**

Other ways to fund me:

[![GitHub Sponsors](https://img.shields.io/github/sponsors/elswork)](https://github.com/sponsors/elswork) [![Donate PayPal](https://img.shields.io/badge/Donate-PayPal-green.svg)](https://www.paypal.com/donate/?business=LFKA5YRJAFYR6&no_recurring=0&item_name=Open+Source+Donation&currency_code=EUR) 
---

**Donate with Bitcoin (BTC):**

`bc1qfxsxxcr2akh2l26m6am0vpwwkhnsua04lmgfef`

[View on Blockchain.com](https://www.blockchain.com/btc/address/bc1qfxsxxcr2akh2l26m6am0vpwwkhnsua04lmgfef)

---

**Donate with Ethereum (ETH):**

`0x186b91982CbB6450Af5Ab6F32edf074dFCE8771c`

[View on Etherscan](https://etherscan.io/address/0x186b91982CbB6450Af5Ab6F32edf074dFCE8771c)

---

*Please note that donations are voluntary and non-refundable. Thank you for your generosity!*