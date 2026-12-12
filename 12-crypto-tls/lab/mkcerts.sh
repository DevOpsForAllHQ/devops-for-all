#!/bin/sh
# Lab PKI for shop.example (a documentation name): root CA -> intermediate CA -> leaf. Build time only.
set -e
D=/etc/ssl/lab; mkdir -p $D; cd $D
cat > ext.cnf <<'X'
[root]
basicConstraints = critical, CA:TRUE
keyUsage = critical, keyCertSign, cRLSign
subjectKeyIdentifier = hash
[inter]
basicConstraints = critical, CA:TRUE, pathlen:0
keyUsage = critical, keyCertSign, cRLSign
subjectKeyIdentifier = hash
authorityKeyIdentifier = keyid
[leaf]
basicConstraints = critical, CA:FALSE
keyUsage = critical, digitalSignature
extendedKeyUsage = serverAuth
subjectAltName = DNS:shop.example
authorityKeyIdentifier = keyid
X
openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:3072 -out root.key
openssl req -x509 -new -key root.key -subj "/O=Lab/CN=Lab Root CA" -days 3650 -sha256 -addext "basicConstraints=critical,CA:TRUE" -addext "keyUsage=critical,keyCertSign,cRLSign" -out root.crt
openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:2048 -out inter.key
openssl req -new -key inter.key -subj "/O=Lab/CN=Lab Intermediate CA" -out inter.csr
openssl x509 -req -in inter.csr -CA root.crt -CAkey root.key -CAcreateserial -days 1825 -sha256 -extfile ext.cnf -extensions inter -out inter.crt
openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:2048 -out shop.key
openssl req -new -key shop.key -subj "/CN=shop.example" -out shop.csr
openssl x509 -req -in shop.csr -CA inter.crt -CAkey inter.key -CAcreateserial -days 90 -sha256 -extfile ext.cnf -extensions leaf -out shop.crt
cat shop.crt inter.crt > shop-chain.crt
chmod 600 *.key; chmod 644 *.crt
rm -f *.csr *.srl ext.cnf root.key
cp root.crt /usr/local/share/ca-certificates/lab-root-ca.crt
update-ca-certificates >/dev/null
