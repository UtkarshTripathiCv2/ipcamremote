import cv2

# --- Configuration ---
#  download ip cam on your phone
# IMPORTANT: Paste the URL from your IP Webcam app and add "/video" at the end.  YOU HAVE TO CHANGE THIS GO TO IP CAMERA APP GO DOWN SELECT SERVER 
URL = "http://[2409:40d0:39:aa2jjhijfjdbsjbbsjvb64de]:8080/video"

print("Connecting to the full camera video stream...")

# Use VideoCapture to open the continuous video stream
cap = cv2.VideoCapture(URL)

# Check if the camera stream opened successfully
if not cap.isOpened():
    print("❌ Error: Could not open video stream.")
    print("Please check the URL (it must end in /video) and your network connection.")
else:
    print("✅ Camera stream connected successfully!")
    print("Press 'q' to quit.")

    # --- Main Loop ---
    while True:
        try:
            # Read one frame from the video stream
            # 'ret' is a boolean that is True if the frame was read successfully
            ret, frame = cap.read()

            # If the frame was not received correctly, skip this iteration
            if not ret or frame is None:
                print("Warning: Dropped or empty frame. Waiting for next one...")
                continue
            
            # --- COMPUTER VISION OPERATION ---
            # Convert the incoming frame from color (BGR) to grayscale
            processed_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            
            # --- Display the results ---
            # Show the processed (grayscale) frame in a window
            cv2.imshow("Phone Camera CV Feed", processed_frame)

        except Exception as e:
            print(f"An error occurred: {e}")
            break
        except KeyboardInterrupt:
            print("\nScript stopped by user.")
            break

        # Wait for the 'q' key to be pressed to exit the loop
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

# --- Cleanup ---
print("Closing the stream.")
# Release the capture object and destroy all windows
cap.release()
cv2.destroyAllWindows()

