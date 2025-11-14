import requests
import time
import random

# Endpoints to test
urls = [
    'http://localhost:5000/hello',
    'http://localhost:5000/custom-instrumentation',
    'http://localhost:5000/generate-error'
]

def generate_load():
    while True:
        try:
            # Pick a random endpoint
            url = random.choice(urls)
            
            # Make the request and print result
            start_time = time.time()
            response = requests.get(url)
            duration = time.time() - start_time
            
            print(f"Called {url} - Status: {response.status_code} - Time: {duration:.2f}s")
            
            # Wait a short random time before next request
            time.sleep(random.uniform(0.1, 0.5))
            
        except KeyboardInterrupt:
            print("\nStopping load generator...")
            break
        except Exception as e:
            print(f"Error hitting {url}: {str(e)}")

if __name__ == "__main__":
    print("Starting load generator (Press Ctrl+C to stop)...")
    generate_load()