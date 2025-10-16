# SSL/TLS & Header Manual Checks

## Commands
```
# Protocols/ciphers
openssl s_client -connect example.com:443 -tls1_0
openssl s_client -connect example.com:443 -tls1_1
openssl s_client -connect example.com:443 -tls1_2
openssl s_client -connect example.com:443 -tls1_3

# Cipher listing (nmap)
nmap --script ssl-enum-ciphers -p443 example.com

# Headers
curl -sI https://example.com | egrep -i 'strict|content-security-policy|x-frame-options|referrer|permissions-policy'
```
