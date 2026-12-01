# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED
# A script to automatically call black formater 

files=""
for folder in elsa materials models scripts tests;
do tmp=`find $folder -name "*.py"`
files="$files $tmp"
done
black $files