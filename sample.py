#!/usr/bin/env python3
"""
Sample demonstrating running 10 instances of 'top' command
This showcases ShellSh's ability to manage multiple concurrent shell sessions
and handle interactive programs like top.
"""

from shellsh import ShellSh
import time

def main():
    print("=== Running 10 instances of 'top' command ===\n")

    # Create 10 shell instances
    shells = []
    for i in range(10):
        sh = ShellSh(f"top_session_{i}")
        shells.append(sh)
        print(f"Created shell session {i+1}/10")

    print("\n=== Starting 'top' in all sessions (non-blocking) ===")
    # Start top in all sessions - all return immediately (non-blocking)
    for i, sh in enumerate(shells):
        # Run top in batch mode with 3 iterations, 1 second delay
        sh.typeenter("top -b -n 3 -d 1")
        print(f"Started 'top' in session {i+1}")

    print("\n=== All commands started! Waiting for completion... ===")

    # Wait for all commands to complete
    for i, sh in enumerate(shells):
        print(f"Waiting for session {i+1} to complete...")
        sh.wait()  # Block until this session's command completes
        print(f"  Session {i+1} completed!")

    print("\n=== Collecting output from all sessions ===\n")

    # Collect and display summary of output from each session
    for i, sh in enumerate(shells):
        output = sh.flush()
        lines = output.split('\n')
        # Show first few lines and line count
        print(f"--- Session {i+1} Output Summary ---")
        print(f"Total lines: {len(lines)}")
        print(f"First 5 lines:")
        for line in lines[:5]:
            if line.strip():
                print(f"  {line[:80]}")  # Truncate long lines
        print()

    print("=== Example: Check if commands are still alive ===")
    # Start a long-running top command in first shell
    print("Starting long-running 'top' in session 1...")
    shells[0].typeenter("top -b -n 100")  # 100 iterations
    time.sleep(0.5)

    print(f"Is session 1 alive? {shells[0].is_alive()}")  # Should be True

    print("Stopping the command...")
    shells[0].stop()  # Send Ctrl+C
    time.sleep(0.5)
    shells[0].flush()  # Clear output

    print(f"Is session 1 alive after stop? {shells[0].is_alive()}")  # Should be False

    print("\n=== Cleaning up all sessions ===")
    # Clean up all sessions
    for i, sh in enumerate(shells):
        sh.close()
        print(f"Closed session {i+1}")

    print("\n=== Demo complete! ===")

if __name__ == "__main__":
    main()
