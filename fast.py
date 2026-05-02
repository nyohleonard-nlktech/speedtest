import speedtest

def perform_speed_test():
    try:
        # Initialize the Speedtest client
        st = speedtest.Speedtest()
        
        print("Locating optimal server based on latency...")
        st.get_best_server()
        
        # Measure Download Speed
        print("Performing Download Test...")
        download_speed = st.download()
        
        # Measure Upload Speed
        print("Performing Upload Test...")
        upload_speed = st.upload()
        
        # Retrieve Latency (Ping)
        results = st.results.dict()
        
        # Convert from bits per second to Megabits per second (Mbps)
        # 1 Megabit = 1,000,000 bits (decimal) or 1,048,576 bits (binary)
        # Standard ISP notation uses decimal: bps / 10**6
        download_mbit = download_speed / 1_000_000
        upload_mbit = upload_speed / 1_000_000
        ping = results['ping']
        
        print("-" * 30)
        print(f"Download Speed: {download_mbit:.2f} Mbps")
        print(f"Upload Speed:   {upload_mbit:.2f} Mbps")
        print(f"Latency (Ping): {ping:.2f} ms")
        print("-" * 30)
        
    except Exception as e:
        print(f"An error occurred during testing: {e}")

if __name__ == "__main__":
    perform_speed_test()