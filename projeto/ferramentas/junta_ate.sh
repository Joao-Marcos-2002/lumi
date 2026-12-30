. "$(dirname "${BASH_SOURCE[0]}")/_amb.sh"
junta () 
{ 
    for n in 1 2 3 4 5 6 7 8 9;
    do
        e=$(bash ferramentas/junta.sh $1 2>&1) && { 
            echo "$1 ok";
            return 0
        };
        id=$(echo "$e" | grep -o "Identifier '[^']*'" | head -1 | cut -d"'" -f2);
        [ -z "$id" ] && { 
            echo "$e" | tail -8;
            return 1
        };
        echo "renomeia $id";
        $PY - "$1" "$id" <<'E'
import re,sys
p=f"{__import__('os').environ['RW']}/videos/{sys.argv[1]}/cenas/fonte.js"; s=open(p,encoding="utf8").read(); s=re.sub(r"(?<![\w$.'])"+re.escape(sys.argv[2])+r"(?![\w$'])",sys.argv[2]+"q",s); open(p,"w",encoding="utf8").write(s)
E

    done
}
cd $R/projeto; junta $1
