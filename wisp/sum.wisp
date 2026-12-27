var s=0
var c=0
for l in read_lines()?{
let r=parse_int(l)
if is_ok(r){s=s+unwrap_or(r,0)}else{c=c+1}
}
print(s,c)
