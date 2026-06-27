# Port Scanner

Attempts a TCP connection on a list of ports on a target machine
and reports whether each port is open or closed.

## How it works
Uses Python's socket module. For each port, connect_ex() attempts
a TCP connection and returns 0 if the port is open.

## Steps
1. Define the target IP and list of ports
2. Loop through each port and attempt a connection
3. Print open or closed for each port

## Notes
Built with the assistance of Claude AI as part of a learning project