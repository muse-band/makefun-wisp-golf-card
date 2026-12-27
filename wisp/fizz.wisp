let ls=read_lines()?
let n=unwrap_or(parse_int(ls[0]),0)
for i in range(1,n+1){
var o=""
for r in slice(ls,1,len(ls)){
let p=split(r," ")
if i%unwrap_or(parse_int(p[0]),1)==0{o=o+p[1]}
}
if o==""{print(i)}else{print(o)}
}
