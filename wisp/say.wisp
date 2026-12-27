let ls=read_lines()?
var s=ls[0]
for _ in range(unwrap_or(parse_int(ls[1]),1)){
print(s)
var o=""
var c=1
for i in range(1,len(s)){
if s[i]==s[i-1]{c=c+1}else{o=o+"{c}"+s[i-1];c=1}
}
s=o+"{c}"+s[len(s)-1]
}
