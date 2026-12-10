# JSON & jq for DevOps: Tame Any JSON: cheat sheet

Every command from the video, by chapter, exactly as typed on screen. Each one is run in `~/json`
(the lab works in a new folder: `mkdir json && cd json`) on the files in [`files/`](files/), and most of them
read `servers.json`: the status API's real answer, saved as a file.

## Opening

Ask the lab's status API for every server: the answer is one long line of JSON.

```sh
curl -s localhost:8080/servers
```

Lina's line: list only the names of the servers that are down, as plain text.

```sh
curl -s localhost:8080/servers |
  jq -r '.servers[] | select(.status == "down") | .name'
```

Install jq on Ubuntu (the video uses Ubuntu 24.04).

```sh
sudo apt install jq
```

## Chapter 1: What JSON Is

Print the type of every value in server.json (string, number, boolean, null, array, object).

```sh
jq '.[] | type' server.json
```

The same data compact, on one line: whitespace does not matter in JSON.

```sh
jq -c . server.json
```

jq rejects trailing.json: a comma after the last item is not allowed.

```sh
jq . trailing.json
```

A second opinion on the same file from Python's JSON checker.

```sh
python3 -m json.tool trailing.json
```

jq rejects single.json: JSON strings need double quotes.

```sh
jq . single.json
```

Python's checker on the single-quoted file.

```sh
python3 -m json.tool single.json
```

jq rejects comment.json: JSON has no comments.

```sh
jq . comment.json
```

JSON Lines: jq reads one object after the other and prints each log line's level.

```sh
jq .level app.log
```

json.tool expects exactly one value, so it fails on a JSON Lines file (Extra data).

```sh
python3 -m json.tool app.log
```

## Chapter 2: jq Basics

Show the jq version (jq-1.7 from the Ubuntu 24.04 package 1.7.1).

```sh
jq --version
```

Save the status API's answer as servers.json (prints nothing).

```sh
curl -s localhost:8080/servers > servers.json
```

Pretty print the file (and check that it is valid JSON); . is the whole input.

```sh
jq . servers.json
```

Get one value by its path: a JSON string, printed with quotes.

```sh
jq '.updated' servers.json
```

-r (raw): the same string as plain text, without quotes, ready for Bash.

```sh
jq -r '.updated' servers.json
```

[0] is the first item of the servers array.

```sh
jq '.servers[0]' servers.json
```

Chain the steps: servers, item 0, its ip.

```sh
jq '.servers[0].ip' servers.json
```

[-1] is the last item.

```sh
jq '.servers[-1].name' servers.json
```

[] goes through every item: the name of each server.

```sh
jq '.servers[].name' servers.json
```

A slice: items 2 and 3 (the end is not included), then each name.

```sh
jq '.servers[2:4][].name' servers.json
```

Error: in .api-version the dash is read as a minus sign.

```sh
jq '.api-version' servers.json
```

Put a key with special characters in double quotes.

```sh
jq '."api-version"' servers.json
```

Error: you cannot take .name of a string.

```sh
jq '.updated.name' servers.json
```

? suppresses the error when the path does not fit (careful: it hides typos too).

```sh
jq '.updated.name?' servers.json
```

The key names of the top-level object, sorted.

```sh
jq 'keys' servers.json
```

How many items are in the servers array.

```sh
jq '.servers | length' servers.json
```

The kind of value of the first server's cpu.

```sh
jq '.servers[0].cpu | type' servers.json
```

## Chapter 3: Filters and Pipes

| passes each server on to the next filter, which takes its name.

```sh
jq '.servers[] | .name' servers.json
```

select() keeps only the items whose condition is true: the whole objects of the down servers.

```sh
jq '.servers[] | select(.status == "down")' servers.json
```

Compare numbers: names of the servers with cpu above 50.

```sh
jq -r '.servers[] | select(.cpu > 50)
  | .name' servers.json
```

Two conditions with and: web servers that are up.

```sh
jq -r '.servers[]
  | select(.role == "web" and .status == "up")
  | .name' servers.json
```

Either condition with or: db servers, or anything above 70 cpu.

```sh
jq -r '.servers[]
  | select(.role == "db" or .cpu > 70)
  | .name' servers.json
```

test() matches a regular expression: names that start with web.

```sh
jq -r '.servers[]
  | select(.name | test("^web")) | .name' servers.json
```

map() applies a filter to every item and returns an array: all cpu values.

```sh
jq -c '.servers | map(.cpu)' servers.json
```

Build a new object that keeps only two fields.

```sh
jq -c '.servers[] | {name, ip}' servers.json
```

Build objects with new key names.

```sh
jq -c '.servers[]
  | {host: .name, state: .status}' servers.json
```

Collect the results into one array with [ ... ].

```sh
jq -c '[.servers[]
  | select(.status == "down") | .name]' servers.json
```

String interpolation: \( ) puts values into a text line.

```sh
jq -r '.servers[]
  | "\(.name) is \(.status)"' servers.json
```

// gives a default when the value is null, missing or false.

```sh
jq -r '.servers[] | .owner // "nobody"' servers.json
```

has() asks whether a key exists: the first server has no owner key.

```sh
jq '.servers[0] | has("owner")' servers.json
```

The last server has an owner key.

```sh
jq '.servers[-1] | has("owner")' servers.json
```

A key set to null still exists: has() says true, the value is null.

```sh
echo '{"owner": null}' | jq 'has("owner"), .owner'
```

A missing key: has() says false, the value is also null.

```sh
echo '{}' | jq 'has("owner"), .owner'
```

## Chapter 4: Shaping Data

Sort the servers by cpu (quietest first) and print the names.

```sh
jq -r '.servers | sort_by(.cpu) | .[].name' servers.json
```

The server with the highest cpu.

```sh
jq -r '.servers | max_by(.cpu) | .name' servers.json
```

One group per role, then the role and how many servers it has.

```sh
jq -c '.servers | group_by(.role)[]
  | {role: .[0].role, n: length}' servers.json
```

The list of roles, sorted, without repeats.

```sh
jq -c '[.servers[].role] | unique' servers.json
```

add sums an array: the total cpu.

```sh
jq '[.servers[].cpu] | add' servers.json
```

Sum divided by count: the average cpu.

```sh
jq '[.servers[].cpu] | add / length' servers.json
```

Count the servers that are down: collect them, then length.

```sh
jq '[.servers[] | select(.status == "down")]
  | length' servers.json
```

to_entries turns an object into a list of {key, value} pairs.

```sh
jq -c 'to_entries' limits.json
```

Turn the object into key=value lines.

```sh
jq -r 'to_entries[] | "\(.key)=\(.value)"' limits.json
```

with_entries changes every pair: here, the keys to upper case.

```sh
jq -c 'with_entries(.key |= ascii_upcase)' limits.json
```

-s (slurp) reads all the log lines into one array: its length is the number of lines.

```sh
jq -s 'length' app.log
```

After -s, count the error lines of the log.

```sh
jq -s 'map(select(.level == "error"))
  | length' app.log
```

-n starts with no input; --arg passes a string, --argjson a JSON value (here a number).

```sh
jq -n --arg host web-9 --argjson port 8080 \
  '{host: $host, port: $port}'
```

--arg always gives a string: "8080", not 8080.

```sh
jq -n --arg port 8080 '{port: $port}'
```

@csv: name and ip as comma-separated lines.

```sh
jq -r '.servers[] | [.name, .ip] | @csv' servers.json
```

@tsv: the same, tab-separated.

```sh
jq -r '.servers[] | [.name, .ip] | @tsv' servers.json
```

@sh: build shell commands with every inserted value safely quoted.

```sh
jq -r '.servers[] | @sh "ping -c 1 \(.ip)"' servers.json
```

Encode a string as base64.

```sh
jq -rn '"changeme" | @base64'
```

Decode base64 back to text.

```sh
jq -rn '"Y2hhbmdlbWU=" | @base64d'
```

## Chapter 5: jq in Your Scripts

Ask the API's health endpoint.

```sh
curl -s localhost:8080/health
```

curl into jq: just the status, as plain text.

```sh
curl -s localhost:8080/health | jq -r .status
```

With -s alone, an HTTP error page goes into jq, which cannot parse it.

```sh
curl -s localhost:8080/nope | jq .status
```

-f fails on HTTP errors and passes nothing on, -S still shows the error, -s hides the progress meter.

```sh
curl -fsS localhost:8080/nope | jq .status
```

-e sets the exit code from the result: a real value ...

```sh
jq -e '.servers[-1].owner' servers.json
```

... gives exit status 0.

```sh
echo $?
```

-e with a null result ...

```sh
jq -e '.servers[0].owner' servers.json
```

Run check.sh (in files/) for a server that is up.

```sh
bash check.sh web-1
```

The same for a server that is down.

```sh
bash check.sh db-2
```

A name that does not exist: no match, so the script says unknown.

```sh
bash check.sh web-9
```

Run down.sh (in files/): one alert line per server that is down.

```sh
bash down.sh
```

Point down.sh at a port where nothing listens: with -fsS and pipefail the outage is an error (rc=1), not "no alerts".

```sh
bash down.sh localhost:9; echo "rc=$?"
```

A shell variable with double quotes inside (prints nothing).

```sh
msg='disk "full" on db-1'
```

Gluing JSON together with echo: the quotes in the value break it.

```sh
echo "{\"text\": \"$msg\"}"
```

jq confirms that the glued text is not valid JSON.

```sh
echo "{\"text\": \"$msg\"}" | jq .
```

Another value, built to sneak in an extra key (prints nothing).

```sh
note='x", "admin": "yes'
```

Glued JSON can also stay valid and carry a key nobody meant.

```sh
echo "{\"text\": \"$note\"}" | jq -c .
```

The safe way: jq -n --arg builds the JSON and escapes the value for you.

```sh
jq -n --arg text "$msg" '{text: $text}'
```

The trap: > empties config.json before jq even reads it (prints nothing).

```sh
jq '.replicas = 3' config.json > config.json
```

Proof: the file is now 0 bytes.

```sh
wc -c config.json
```

The safe edit: write to a temporary file, then mv it over the original (jq has no in-place option).

```sh
jq '.replicas = 3' config.json > tmp.json &&
  mv tmp.json config.json
```

Check the result: replicas is now 3.

```sh
cat config.json
```

JSON Lines: keep only the error lines of the log.

```sh
jq -c 'select(.level == "error")' app.log
```

Just the messages of the error lines, as plain text.

```sh
jq -r 'select(.level == "error") | .msg' app.log
```

## Chapter 6: Real DevOps JSON

ip -j prints network information as JSON (here the loopback interface).

```sh
ip -j -br addr show lo
```

The addresses of that interface.

```sh
ip -j -br addr show lo | jq -r '.[0].addr_info[].local'
```

Docker Compose prints the full compose.yaml as JSON (no Docker engine needed).

```sh
docker compose config --format json
```

The service names.

```sh
docker compose config --format json |
  jq -c '.services | keys'
```

The published port of the web service: a string here, so check the type before you compare.

```sh
docker compose config --format json |
  jq '.services.web.ports[0].published'
```

kubectl builds a Deployment and prints it as JSON into deploy.json; --dry-run=client sends nothing to a cluster.

```sh
kubectl create deployment shop --image=nginx:1.27 \
  --replicas=3 --dry-run=client -o json > deploy.json
```

The first lines: kind, apiVersion, metadata, spec.

```sh
head -n 12 deploy.json
```

The number of replicas.

```sh
jq '.spec.replicas' deploy.json
```

The container images of the Deployment.

```sh
jq -r '.spec.template.spec.containers[].image' deploy.json
```

kubectl builds a Secret the same way, into secret.json (nothing is sent anywhere).

```sh
kubectl create secret generic db-pass \
  --from-literal=password=changeme \
  --dry-run=client -o json > secret.json
```

The Secret's data: the value is base64.

```sh
jq '.data' secret.json
```

@base64d decodes it: base64 is encoding, not encryption.

```sh
jq -r '.data.password | @base64d' secret.json
```

Initialize the Terraform folder with main.tf (in files/: outputs only, no providers).

```sh
terraform init -no-color
```

Apply: 0 resources, only the outputs are saved.

```sh
terraform apply -auto-approve -no-color
```

Terraform's outputs as JSON: each has sensitive, type and value.

```sh
terraform output -json
```

The list of web IPs from the outputs.

```sh
terraform output -json | jq -r '.web_ips.value[]'
```

The instance IDs from ec2-example.json (an example shaped like the documented aws ec2 describe-instances output).

```sh
jq -r '.Reservations[].Instances[].InstanceId' \
  ec2-example.json
```

Only the IDs of the stopped instances.

```sh
jq -r '.Reservations[].Instances[]
  | select(.State.Name == "stopped")
  | .InstanceId' ec2-example.json
```

## Chapter 7: Traps and Tips

Trap: in double quotes the shell eats the inner quotes and jq gets a broken filter.

```sh
jq ".servers[] | select(.name == "web-1")" servers.json
```

Trap: in double quotes the shell replaces $host (empty here) before jq sees it.

```sh
jq -n --arg host web-1 "{name: $host}"
```

Single quotes around the filter: jq gets $host from --arg.

```sh
jq -n --arg host web-1 '{name: $host}'
```

Error: Cannot index array with string. An array needs [] first (.servers[].name).

```sh
jq '.servers.name' servers.json
```

Error: Cannot iterate over null. Usually a typo in a key (here .server instead of .servers).

```sh
jq '.server[]' servers.json
```

Trap: // also replaces false, so false // true gives true. For booleans use has().

```sh
echo '{"debug": false}' | jq '.debug // true'
```

jq 1.7 keeps the digits of a big integer when it only prints it.

```sh
echo '{"id": 12345678901234567890}' | jq '.id'
```

Math turns it into a floating point number: digits are lost. Keep long IDs as strings.

```sh
echo '{"id": 12345678901234567890}' | jq '.id + 1'
```

Duplicate keys: jq keeps the last one.

```sh
echo '{"port": 80, "port": 8080}' | jq -c .
```

jq keeps the key order of the input ...

```sh
echo '{"b": 1, "a": 2}' | jq -c .
```

... and -S sorts the keys. Objects are unordered: do not depend on order.

```sh
echo '{"b": 1, "a": 2}' | jq -c -S .
```

-r on an array still prints JSON.

```sh
jq -r '.servers[0].tags' servers.json
```

join() turns an array of strings into one plain line.

```sh
jq -r '.servers[0].tags | join(",")' servers.json
```

jq is forgiving: it accepts 007, which is not valid JSON.

```sh
echo '{"port": 007}' | jq -c .
```

Python's json.tool is stricter and rejects it.

```sh
echo '{"port": 007}' | python3 -m json.tool
```

No jq? yq can read JSON too (python3 -m json.tool can pretty print).

```sh
yq -o json '.servers[0].name' servers.json
```

## Wrapping Up: the cheat sheet card from the video

- **Pretty · compact**: `jq . f · jq -c . f`
- **Path**: `.a.b · .[0] · .[-1] · .[]`
- **Raw text**: `jq -r '.name'`
- **Filter**: `select(.status == "down")`
- **Build**: `{name, ip} · [ … ] · "\(.x)"`
- **Default**: `.owner // "none"`
- **Shape**: `sort_by · group_by · unique · add · length`
- **Shell values**: `jq -n --arg k "$v" '{k: $k}'`
- **Exit code**: `jq -e '…' f && …`
- **Formats**: `@csv · @tsv · @sh · @base64d`
