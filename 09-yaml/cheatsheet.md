# YAML for DevOps: The Easy Way: cheat sheet

## Opening

Run the shop's (fictional) deploy script on `shop.yaml`: with a bare `NO` in the list, Norway stays CLOSED and there is no error.

```sh
shop-deploy shop.yaml
```

Ask PyYAML directly: a bare `NO` is read as `False`.

```sh
python3 -c 'import yaml; print(yaml.safe_load("NO"))'
```

## Chapter 1: What YAML Is

Check the yq version (the Go yq by Mike Farah, v4).

```sh
yq --version | grep -o 'version.*'
```

Convert a YAML file to JSON with yq: the same data.

```sh
yq -o=json server.yaml
```

Load a YAML file with Python (PyYAML `safe_load`) and print what the program really gets.

```sh
python3 load.py server.yaml
```

A YAML parser reads the JSON file too: same result.

```sh
python3 load.py server.json
```

## Chapter 2: Keys, Values and Indentation

See the types: string, integer, float, boolean and null (`null`, `~` or nothing).

```sh
python3 load.py types.yaml
```

No space after the colon: `port:8080` is not a key and a value (a real error).

```sh
yq nospace.yaml
```

A tab in the indentation is an error: YAML indents with spaces only.

```sh
yq tab.yaml
```

Show the nesting as JSON. Run it again after moving `port` to another level: the meaning changes without any error, and one space off is an error.

```sh
yq -o=json nested.yaml
```

## Chapter 3: Lists and Nesting

Load the list of servers (later, a list of maps: the shape of containers and tasks).

```sh
python3 load.py servers.yaml
```

A path into the data: the name of the first server.

```sh
yq '.servers[0].name' servers.yaml
```

The first port of the third server.

```sh
yq '.servers[2].ports[0]' servers.yaml
```

The names of all servers.

```sh
yq '.servers[].name' servers.yaml
```

Flow style: lists in `[ ]`, maps in `{ }`, and empty ones.

```sh
python3 load.py shapes.yaml
```

## Chapter 4: Strings and Quoting

When you need quotes: a space and `#` start a comment (so `#1 seller` needs quotes), and so do values with `: ` or starting with `*`.

```sh
python3 load.py quotes.yaml
```

An unquoted `: ` inside a value is an error.

```sh
yq colon.yaml
```

Single quotes: backslashes stay as they are.

```sh
yq '.single' escapes.yaml
```

Double quotes: `
` becomes a real line break.

```sh
yq '.double' escapes.yaml
```

In single quotes, write a quote as two quotes.

```sh
yq '.its' escapes.yaml
```

The pipe `|` keeps every line break (good for scripts).

```sh
yq '.script' block.yaml
```

The greater-than sign `>` folds the lines into one.

```sh
yq '.about' block.yaml
```

`|` keeps the last line break, `|-` strips it.

```sh
python3 load.py chomp.yaml
```

## Chapter 5: The Traps

PyYAML (YAML 1.1 rules): NO is false, yes and on are true, 1.10 is 1.1, 010 is 8, 22:22 is 1342.

```sh
python3 load.py traps.yaml
```

yq (mostly YAML 1.2 rules) reads the same file differently.

```sh
yq -o=json traps.yaml
```

Ask yq which type it gave a value: `1.10` is a float.

```sh
yq '.version | tag' traps.yaml
```

What Ansible makes of NO, yes and 1.10 in a playbook's vars.

```sh
ansible-playbook vars.yaml | grep msg
```

What Docker Compose makes of them in an environment block.

```sh
docker compose -f web.yaml config | grep -A4 environment
```

A Kubernetes checker rejects a boolean where a ConfigMap wants a string (kubeconform downloads the schemas, so it needs internet).

```sh
kubeconform cm.yaml | grep -o "at '/data.*"
```

A duplicate key: PyYAML keeps the last value, silently.

```sh
python3 load.py dup.yaml
```

yamllint catches the duplicate key.

```sh
yamllint dup.yaml
```

The fix is quotes: now PyYAML reads strings...

```sh
python3 load.py fixed.yaml
```

...and so does yq.

```sh
yq -o=json fixed.yaml
```

With `"NO"` quoted, Norway opens.

```sh
shop-deploy shop.yaml
```

## Chapter 6: Many Documents, Anchors and Merges

Two documents in one file, separated by `---`: yq reads each.

```sh
yq '.kind' two.yaml
```

`yaml.safe_load` wants exactly one document: a real error.

```sh
python3 load.py two.yaml
```

An anchor `&` names a value, an alias `*` reuses it.

```sh
python3 load.py alias.yaml
```

The merge key `<<` copies an anchored map and lets you override keys.

```sh
python3 load.py merge.yaml
```

Docker Compose supports the merge key too: see the final config.

```sh
docker compose -f merge.yaml config
```

## Chapter 7: Tools: yamllint and yq

Lint a file with yamllint: warnings and errors with line and column. Run it again after adding `.yamllint` (the document-start warning is gone), and after cleaning the file (no output means clean).

```sh
yamllint messy.yaml
```

The exit code: 1 when yamllint found errors, 0 when the file is clean.

```sh
echo $?
```

Select only the servers whose role is db.

```sh
yq '.servers[] | select(.role == "db")' servers.yaml
```

Edit a file in place with `-i`: set the version to the string "1.10".

```sh
yq -i '.version = "1.10"' shop.yaml
```

See the edited file.

```sh
cat shop.yaml
```

Convert JSON to YAML.

```sh
yq -o=yaml server.json
```

## Chapter 8: Reading Real Files

List the services of a Compose file.

```sh
yq '.services | keys' compose.yaml
```

Let Docker Compose check the file (`compose.yaml` in this folder); no Docker daemon needed.

```sh
docker compose config --quiet && echo valid
```

The kinds in a Kubernetes file with two documents.

```sh
yq '.kind' k8s.yaml
```

Validate the Kubernetes file against the schemas (needs internet for the schemas).

```sh
kubeconform -summary k8s.yaml
```

The task names of an Ansible playbook.

```sh
yq '.[0].tasks[].name' site.yaml
```

Let Ansible check the playbook's syntax.

```sh
ansible-playbook --syntax-check site.yaml
```

The script of the deploy job in a CI pipeline file.

```sh
yq '.deploy.script' .gitlab-ci.yml
```

Lint all four files at once: no output, they are clean.

```sh
yamllint compose.yaml k8s.yaml site.yaml .gitlab-ci.yml
```

Exit code 0.

```sh
echo $?
```
