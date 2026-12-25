#!/bin/bash
# copy_site.sh <flagonquest repo> <out>: the site as it is now, with its scripts saved next to it.
set -e
mkdir -p "$2/vendor"; cp -r "$1"/{index,rulebook,glossary}.html "$1"/data "$1"/assets "$2"/
cd "$2"; t=$(mktemp -d)
for x in react@18.3.1 react-dom@18.3.1 @babel/standalone@7.26.4 qrcode-generator@1.4.4; do (cd "$t" && tar xzf "$(npm pack -s "$x")" && mv package "$(echo "$x" | tr -d @/)"); done
cp "$t"/react18.3.1/umd/react.production.min.js "$t"/react-dom18.3.1/umd/react-dom.production.min.js "$t"/babelstandalone7.26.4/babel.min.js "$t"/qrcode-generator1.4.4/qrcode.js vendor/
sed -i -E 's#https://unpkg.com/[^"]*/([^/"]+\.js)#vendor/\1#' *.html
grep -c 'src="vendor' index.html
