var m={}
for c in lower(read_input()?){
if c>="a" and c<="z"{m=put(m,c,unwrap_or(get(m,c),0)+1)}
}
var ks=[]
for k in m{ks=push(ks,k)}
for k in sort_by(sort(ks),fn(k){0-unwrap_or(get(m,k),0)}){
print(k,unwrap_or(get(m,k),0))
}
