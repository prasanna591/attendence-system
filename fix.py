"""
Diagnostic script to test camera and face recognition
Run this before starting the main app to check for issues
"""

import cv2
import face_recognition
import numpy as np

print("=" * 60)
print("DIAGNOSTIC TEST - Smart Attendance System")
print("=" * 60)

# Test 1: Camera Test
print("\n[Test 1] Testing Camera...")
try:
    cam = cv2.VideoCapture(0)
    if cam.isOpened():
        print("✅ Camera opened successfully")
        
        ret, frame = cam.read()
        if ret:
            print(f"✅ Frame captured: {frame.shape}")
        else:
            print("❌ Failed to read frame")
        
        cam.release()
        print("✅ Camera released")
    else:
        print("❌ Cannot open camera")
        print("   Try: Close other apps using camera (Zoom, Teams, etc.)")
except Exception as e:
    print(f"❌ Camera Error: {e}")

# Test 2: Face Recognition Library
print("\n[Test 2] Testing Face Recognition Library...")
try:
    # Create a simple test image
    test_image = np.zeros((100, 100, 3), dtype=np.uint8)
    face_locations = face_recognition.face_locations(test_image)
    print("✅ Face recognition library working")
except Exception as e:
    print(f"❌ Face Recognition Error: {e}")

# Test 3: Memory Test
print("\n[Test 3] Testing Memory Handling...")
try:
    # Test numpy array operations
    test_array = np.random.rand(128).astype(np.float64)
    test_copy = test_array.copy()
    
    # Test encoding/decoding
    blob = test_array.tobytes()
    decoded = np.frombuffer(blob, dtype=np.float64).copy()
    
    if np.array_equal(test_array, decoded):
        print("✅ Memory handling working correctly")
    else:
        print("❌ Memory handling issue detected")
except Exception as e:
    print(f"❌ Memory Test Error: {e}")

# Test 4: Database Check
print("\n[Test 4] Checking Database...")
try:
    import sqlite3
    conn = sqlite3.connect('attendance.db')
    c = conn.cursor()
    
    c.execute('SELECT COUNT(*) FROM students')
    student_count = c.fetchone()[0]
    print(f"✅ Database accessible: {student_count} students registered")
    
    c.execute('SELECT COUNT(*) FROM attendance')
    attendance_count = c.fetchone()[0]
    print(f"✅ Attendance records: {attendance_count} entries")
    
    conn.close()
except Exception as e:
    print(f"❌ Database Error: {e}")

# Test 5: OpenCV Build Info
print("\n[Test 5] OpenCV Configuration...")
try:
    print(f"✅ OpenCV Version: {cv2.__version__}")
    print(f"✅ OpenCV Build Info: {cv2.getBuildInformation()[:200]}...")
except Exception as e:
    print(f"❌ OpenCV Error: {e}")

print("\n" + "=" * 60)
print("DIAGNOSTIC COMPLETE")
print("=" * 60)

print("\nRECOMMENDATIONS:")
print("1. If camera test failed: Close other apps using camera")
print("2. If memory test failed: Restart Python/Computer")
print("3. If face recognition failed: Reinstall face-recognition library")
print("   Command: pip install --upgrade face-recognition")
print("\nIf all tests pass, your system is ready!")
print("=" * 60)