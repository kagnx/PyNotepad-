#!/usr/bin/env python3
"""
PyNotepad++ Dil Desenleri (35+ Dil)
"""

from PyQt6.QtGui import QColor


def _c(r, g, b):
    return QColor(r, g, b)


# ════════════════════════════════════════════════════════════════
# SÖZDİZİMİ VURGULAMA DESENLERİ
# ════════════════════════════════════════════════════════════════

PATTERNS = {
    "python": [
        {"name": "comment", "pattern": r"#.*$", "color": _c(0, 128, 0), "flags": "MULTILINE"},
        {"name": "docstring", "pattern": r'"""[\s\S]*?"""|\'\'\'[\s\S]*?\'\'\'', "color": _c(149, 168, 184), "flags": "DOTALL"},
        {"name": "string", "pattern": r'(?<!\\)(?:f)?(""".*?"""|\'\'\'.*?\'\'\'|"[^"]*"|\'[^\']*\')', "color": _c(220, 50, 47)},
        {"name": "keyword", "pattern": r"\b(def|class|if|elif|else|for|while|return|import|from|as|with|yield|lambda|try|except|finally|raise|in|not|and|or|is|True|False|None|self|global|nonlocal|pass|break|continue)\b", "color": _c(133, 153, 0)},
        {"name": "builtin", "pattern": r"\b(print|len|range|int|str|float|list|dict|tuple|set|type|input|open|super|isinstance|hasattr|getattr|setattr|enumerate|zip|map|filter|sorted|reversed|any|all|sum|max|min)\b", "color": _c(42, 161, 152)},
        {"name": "number", "pattern": r"\b\d+(\.\d+)?\b", "color": _c(203, 75, 22)},
    ],
    "javascript": [
        {"name": "comment", "pattern": r"(//.*$|/\*[\s\S]*?\*/)", "color": _c(149, 168, 184), "flags": "MULTILINE|DOTALL"},
        {"name": "string", "pattern": r'(`[^`]*`|"[^"]*"|\'[^\']*\')', "color": _c(220, 50, 47)},
        {"name": "keyword", "pattern": r"\b(const|let|var|function|return|if|else|for|while|do|switch|case|break|continue|class|extends|import|export|default|async|await|try|catch|finally|throw|new|this|super)\b", "color": _c(133, 153, 0)},
        {"name": "builtin", "pattern": r"\b(console|document|window|Math|JSON|Array|Object|String|Number|Boolean|Error|Promise)\b", "color": _c(42, 161, 152)},
        {"name": "number", "pattern": r"\b\d+(\.\d+)?\b", "color": _c(203, 75, 22)},
    ],
    "typescript": [
        {"name": "comment", "pattern": r"(//.*$|/\*[\s\S]*?\*/)", "color": _c(149, 168, 184), "flags": "MULTILINE|DOTALL"},
        {"name": "string", "pattern": r'(`[^`]*`|"[^"]*"|\'[^\']*\')', "color": _c(220, 50, 47)},
        {"name": "keyword", "pattern": r"\b(const|let|var|function|return|if|else|for|while|do|switch|case|break|continue|class|extends|import|export|default|async|await|try|catch|finally|throw|new|this|super|type|interface|enum|implements|abstract|declare|namespace|module|as|is|keyof|readonly|private|protected|public|static|override|infer|never|unknown|any|void|null|undefined|true|false)\b", "color": _c(133, 153, 0)},
        {"name": "type", "pattern": r"\b(string|number|boolean|any|unknown|never|void|null|undefined|object|symbol|bigint|Array|Map|Set|Promise|Record|Partial|Required|Readonly|Pick|Omit|Exclude|Extract|ReturnType|InstanceType)\b", "color": _c(42, 161, 152)},
        {"name": "number", "pattern": r"\b(0x[0-9a-fA-F]+|0b[01]+|\d+(\.\d+)?([eE][+-]?\d+)?[fFdDn]?)\b", "color": _c(203, 75, 22)},
    ],
    "c": [
        {"name": "comment", "pattern": r"(//.*$|/\*[\s\S]*?\*/)", "color": _c(149, 168, 184), "flags": "MULTILINE|DOTALL"},
        {"name": "string", "pattern": r'(?<!\\)(L|u8)?(".*?"|\'[^\']*\')', "color": _c(220, 50, 47)},
        {"name": "preprocessor", "pattern": r"^\s*#\s*(include|define|ifdef|ifndef|endif|pragma|if|else|elif|undef|error|warning)", "color": _c(189, 147, 249), "flags": "MULTILINE"},
        {"name": "keyword", "pattern": r"\b(auto|break|case|char|const|continue|default|do|double|else|enum|extern|float|for|goto|if|inline|int|long|register|restrict|return|short|signed|sizeof|static|struct|switch|typedef|union|unsigned|void|volatile|while|_Bool|_Complex|_Imaginary|bool|true|false)\b", "color": _c(133, 153, 0)},
        {"name": "number", "pattern": r"\b(0x[0-9a-fA-F]+|0b[01]+|0o[0-7]+|\d+(\.\d+)?([eE][+-]?\d+)?[fFlLuU]*)\b", "color": _c(203, 75, 22)},
    ],
    "cpp": [
        {"name": "comment", "pattern": r"(//.*$|/\*[\s\S]*?\*/)", "color": _c(149, 168, 184), "flags": "MULTILINE|DOTALL"},
        {"name": "string", "pattern": r'(?<!\\)(L|R|u8|u|U)?(".*?"|\'[^\']*\')', "color": _c(220, 50, 47)},
        {"name": "preprocessor", "pattern": r"^\s*#\s*(include|define|ifdef|ifndef|endif|pragma|if|else|elif|undef|error|warning|using|namespace|import|module|export)", "color": _c(189, 147, 249), "flags": "MULTILINE"},
        {"name": "keyword", "pattern": r"\b(auto|break|case|catch|char|class|const|constexpr|consteval|constinit|continue|co_await|co_return|co_yield|default|delete|do|double|dynamic_cast|else|enum|explicit|export|extern|float|for|friend|goto|if|inline|int|long|mutable|namespace|new|noexcept|nullptr|operator|private|protected|public|register|reinterpret_cast|return|short|signed|sizeof|static|static_assert|static_cast|struct|switch|template|this|thread_local|throw|try|typedef|typeid|typename|union|unsigned|using|virtual|void|volatile|while|wchar_t|char8_t|char16_t|char32_t|true|false|concept|requires|decltype)\b", "color": _c(133, 153, 0)},
        {"name": "builtin", "pattern": r"\b(string|vector|map|set|list|queue|stack|deque|array|pair|tuple|shared_ptr|unique_ptr|weak_ptr|optional|variant|any|nullptr_t|size_t|ptrdiff_t|int8_t|int16_t|int32_t|int64_t|uint8_t|uint16_t|uint32_t|uint64_t|float_t|double_t|bool|true|false|nullptr|NULL|EOF|stdin|stdout|stderr|cin|cout|cerr|clog|endl|flush|setw|setfill|setprecision|fixed|scientific|hex|oct|dec|left|right|internal|showpos|showbase|uppercase|lowercase|boolalpha|noboolalpha|skipws|noskipws|unitbuf|nounitbuf|hexfloat|defaultfloat)\b", "color": _c(42, 161, 152)},
        {"name": "number", "pattern": r"\b(0x[0-9a-fA-F]+|0b[01]+|0o[0-7]+|\d+(\.\d+)?([eE][+-]?\d+)?[fFlLuU]*)\b", "color": _c(203, 75, 22)},
    ],
    "csharp": [
        {"name": "comment", "pattern": r"(//.*$|/\*[\s\S]*?\*/)", "color": _c(149, 168, 184), "flags": "MULTILINE|DOTALL"},
        {"name": "string", "pattern": r'(?<!\\)("@[^"]*"|"[^"]*"|\'[^\']*\')', "color": _c(220, 50, 47)},
        {"name": "keyword", "pattern": r"\b(abstract|as|base|bool|break|byte|case|catch|char|checked|class|const|continue|decimal|default|delegate|do|double|else|enum|event|explicit|extern|false|finally|fixed|float|for|foreach|goto|if|implicit|in|int|interface|internal|is|lock|long|namespace|new|null|object|operator|out|override|params|private|protected|public|readonly|ref|return|sbyte|sealed|short|sizeof|stackalloc|static|string|struct|switch|this|throw|true|try|typeof|uint|ulong|unchecked|unsafe|ushort|using|var|virtual|void|volatile|while|yield)\b", "color": _c(133, 153, 0)},
        {"name": "type", "pattern": r"\b(Boolean|Byte|Char|DateTime|Decimal|Double|Guid|Int16|Int32|Int64|Object|SByte|Single|String|TimeSpan|UInt16|UInt32|UInt64|Array|List|Dictionary|HashSet|Queue|Stack|LinkedList|SortedList|SortedDictionary|ConcurrentDictionary|ConcurrentQueue|ConcurrentStack|BlockingCollection|Lazy|Task|CancellationToken|CancellationTokenSource|TaskCompletionSource|Parallel|Thread|ThreadPool|Mutex|SemaphoreSlim|ManualResetEvent|AutoResetEvent|ReaderWriterLockSlim|Monitor|Interlocked|Volatile|SpinWait|SpinLock|Barrier|CountdownEvent)\b", "color": _c(42, 161, 152)},
        {"name": "number", "pattern": r"\b(0x[0-9a-fA-F]+|0b[01]+|\d+(\.\d+)?([eE][+-]?\d+)?[fFdDmM]?)\b", "color": _c(203, 75, 22)},
    ],
    "java": [
        {"name": "comment", "pattern": r"(//.*$|/\*[\s\S]*?\*/)", "color": _c(149, 168, 184), "flags": "MULTILINE|DOTALL"},
        {"name": "string", "pattern": r'(?<!\\)("[^"]*"|\'[^\']*\')', "color": _c(220, 50, 47)},
        {"name": "annotation", "pattern": r"@\w+", "color": _c(189, 147, 249)},
        {"name": "keyword", "pattern": r"\b(abstract|assert|boolean|break|byte|case|catch|char|class|const|continue|default|do|double|else|enum|extends|final|finally|float|for|goto|if|implements|import|instanceof|int|interface|long|native|new|null|package|private|protected|public|return|short|static|strictfp|super|switch|synchronized|this|throw|throws|transient|try|void|volatile|while|var|yield|record|sealed|permits)\b", "color": _c(133, 153, 0)},
        {"name": "type", "pattern": r"\b(String|Integer|Double|Float|Boolean|Long|Short|Byte|Character|Object|Class|System|Math|Array|List|Map|Set|Collection|Collections|Stream|Optional|Exception|RuntimeException|IOException|ArrayList|HashMap|HashSet|LinkedList|TreeMap|TreeSet|Queue|Stack|Vector|Hashtable)\b", "color": _c(42, 161, 152)},
        {"name": "number", "pattern": r"\b(0x[0-9a-fA-F]+|0b[01]+|\d+(\.\d+)?([eE][+-]?\d+)?[fFdDlL]?)\b", "color": _c(203, 75, 22)},
    ],
    "go": [
        {"name": "comment", "pattern": r"(//.*$|/\*[\s\S]*?\*/)", "color": _c(149, 168, 184), "flags": "MULTILINE|DOTALL"},
        {"name": "string", "pattern": r'(`[^`]*`|"[^"]*"|\'[^\']*\')', "color": _c(220, 50, 47)},
        {"name": "keyword", "pattern": r"\b(break|case|chan|const|continue|default|defer|else|fallthrough|for|func|go|goto|if|import|interface|map|package|range|return|select|struct|switch|type|var|true|false|iota|nil)\b", "color": _c(133, 153, 0)},
        {"name": "builtin", "pattern": r"\b(append|cap|close|complex|copy|delete|imag|len|make|new|panic|print|println|real|recover|error|string|int|int8|int16|int32|int64|uint|uint8|uint16|uint32|uint64|float32|float64|complex64|complex128|bool|byte|rune|any|comparable)\b", "color": _c(42, 161, 152)},
        {"name": "number", "pattern": r"\b(0x[0-9a-fA-F]+|0o[0-7]+|0b[01]+|\d+(\.\d+)?([eE][+-]?\d+)?[i]?)\b", "color": _c(203, 75, 22)},
    ],
    "rust": [
        {"name": "comment", "pattern": r"(//.*$|/\*[\s\S]*?\*/)", "color": _c(149, 168, 184), "flags": "MULTILINE|DOTALL"},
        {"name": "string", "pattern": r'(?<!\\)(".*?"|\'[^\']*\')', "color": _c(220, 50, 47)},
        {"name": "keyword", "pattern": r"\b(fn|let|mut|if|else|for|while|loop|match|struct|enum|impl|pub|use|crate|mod|return|self|super|true|false|where)\b", "color": _c(133, 153, 0)},
        {"name": "number", "pattern": r"\b\d+(\.\d+)?\b", "color": _c(203, 75, 22)},
    ],
    "ruby": [
        {"name": "comment", "pattern": r"#.*$", "color": _c(149, 168, 184), "flags": "MULTILINE"},
        {"name": "string", "pattern": r'(?<!\\)("[^"]*"|\'[^\']*\')', "color": _c(220, 50, 47)},
        {"name": "keyword", "pattern": r"\b(alias|and|begin|break|case|class|def|defined\?|do|else|elsif|end|ensure|false|for|if|in|module|next|nil|not|or|redo|rescue|retry|return|self|super|then|true|undef|unless|until|when|while|yield)\b", "color": _c(133, 153, 0)},
        {"name": "symbol", "pattern": r":\w+", "color": _c(42, 161, 152)},
        {"name": "number", "pattern": r"\b(0x[0-9a-fA-F]+|0o[0-7]+|0b[01]+|\d+(\.\d+)?([eE][+-]?\d+)?[ri]?)\b", "color": _c(203, 75, 22)},
    ],
    "php": [
        {"name": "comment", "pattern": r"(//.*$|#.*$|/\*[\s\S]*?\*/)", "color": _c(149, 168, 184), "flags": "MULTILINE|DOTALL"},
        {"name": "string", "pattern": r'(?<!\\)("[^"]*"|\'[^\']*\')', "color": _c(220, 50, 47)},
        {"name": "variable", "pattern": r"\$\w+", "color": _c(189, 147, 249)},
        {"name": "keyword", "pattern": r"\b(and|as|break|callable|case|catch|class|clone|const|continue|declare|default|die|do|echo|else|elseif|empty|enddeclare|endfor|endforeach|endif|endswitch|endwhile|eval|exit|extends|final|finally|fn|for|foreach|function|global|goto|if|implements|include|include_once|instanceof|insteadof|interface|isset|list|match|namespace|new|or|print|private|protected|public|readonly|require|require_once|return|static|switch|throw|trait|try|unset|use|var|while|xor|yield|yield from)\b", "color": _c(133, 153, 0)},
        {"name": "number", "pattern": r"\b(0x[0-9a-fA-F]+|0b[01]+|\d+(\.\d+)?([eE][+-]?\d+)?)\b", "color": _c(203, 75, 22)},
    ],
    "sql": [
        {"name": "comment", "pattern": r"(--.*$|/\*[\s\S]*?\*/)", "color": _c(149, 168, 184), "flags": "MULTILINE|DOTALL"},
        {"name": "string", "pattern": r"'[^']*'", "color": _c(220, 50, 47)},
        {"name": "keyword", "pattern": r"\b(SELECT|INSERT|UPDATE|DELETE|FROM|WHERE|JOIN|LEFT|RIGHT|INNER|OUTER|ON|AND|OR|NOT|IN|EXISTS|BETWEEN|LIKE|ORDER|BY|GROUP|HAVING|LIMIT|OFFSET|UNION|ALL|DISTINCT|AS|SET|VALUES|INTO|CREATE|ALTER|DROP|TABLE|INDEX|VIEW|DATABASE|TRIGGER|PROCEDURE|FUNCTION|IF|ELSE|BEGIN|END|DECLARE|CURSOR|OPEN|FETCH|CLOSE|DEALLOCATE|EXEC|EXECUTE|GRANT|REVOKE|COMMIT|ROLLBACK|SAVEPOINT|TRANSACTION|IS|NULL|TRUE|FALSE|PRIMARY|KEY|FOREIGN|REFERENCES|CONSTRAINT|UNIQUE|CHECK|DEFAULT|AUTO_INCREMENT|SERIAL|IDENTITY|RETURNING|WITH|RECURSIVE|CASE|WHEN|THEN|ELSE|END|CAST|CONVERT|COALESCE|NULLIF|GREATEST|LEAST|ROWNUM|ROW_NUMBER|RANK|DENSE_RANK|NTILE|LAG|LEAD|FIRST_VALUE|LAST_VALUE|NTH_VALUE|OVER|PARTITION|ASC|DESC|RANGE|ROWS|GROUPS|UNBOUNDED|PRECEDING|FOLLOWING|CURRENT|ROW|EXCLUDE|TIES|NO|TEMPORARY|REPLACE|RENAME|TRUNCATE|CASCADE|RESTRICT|ACTION|MATCH|FULL|PARTIAL|SIMPLE|INITIALLY|DEFERRED|IMMEDIATE|FOR|NO|SHARE|OF|SKIP|LOCKED|NOWAIT|WAIT|FETCH|NEXT|PRIOR|FIRST|LAST|ABSOLUTE|RELATIVE|ONLY|SCROLL)\b", "color": _c(133, 153, 0)},
        {"name": "function", "pattern": r"\b(COUNT|SUM|AVG|MIN|MAX|ABS|ROUND|CEIL|FLOOR|MOD|POWER|SQRT|LOG|EXP|LN|SIN|COS|TAN|ASIN|ACOS|ATAN|ATAN2|PI|RADIANS|DEGREES|TRUNCATE|SIGN|WIDTH_BUCKET|EXTRACT|DATE_PART|DATE_TRUNC|DATEADD|DATEDIFF|GETDATE|NOW|CURRENT_TIMESTAMP|CURRENT_DATE|CURRENT_TIME|LOCALTIME|LOCALTIMESTAMP|AGE|TO_CHAR|TO_DATE|TO_NUMBER|TO_TIMESTAMP|TO_TIMESTAMPTZ|STRING_AGG|ARRAY_AGG|JSON_AGG|JSONB_AGG|JSON_OBJECT_AGG|JSONB_OBJECT_AGG|XMLAGG|PERCENTILE_CONT|PERCENTILE_DISC|MODE|CONTAINS|OVERLAPS|SAME|INTERSECTS|STORAGE|PG_SIZE_PRETTY|PG_TABLE_SIZE|PG_TOTAL_RELATION_SIZE|PG_INDEX_SIZE|PG_RELATION_SIZE|PG_COLUMN_SIZE)\b", "color": _c(42, 161, 152)},
        {"name": "number", "pattern": r"\b\d+(\.\d+)?\b", "color": _c(203, 75, 22)},
    ],
    "kotlin": [
        {"name": "comment", "pattern": r"(//.*$|/\*[\s\S]*?\*/)", "color": _c(149, 168, 184), "flags": "MULTILINE|DOTALL"},
        {"name": "string", "pattern": r'(?<!\\)("""[\s\S]*?"""|"[^"]*"|\'[^\']*\')', "color": _c(220, 50, 47)},
        {"name": "annotation", "pattern": r"@\w+", "color": _c(189, 147, 249)},
        {"name": "keyword", "pattern": r"\b(as|break|class|continue|do|else|false|for|fun|if|in|interface|is|null|object|package|return|super|this|throw|true|try|typealias|typeof|val|var|when|while|by|catch|constructor|delegate|dynamic|enum|final|finally|get|init|param|property|receiver|set|setparam|vararg|actual|abstract|annotation|companion|const|crossinline|data|enum|expect|external|final|infix|inline|inner|internal|lateinit|noinline|open|operator|out|override|private|protected|public|reified|sealed|suspend|tailrec|vararg)\b", "color": _c(133, 153, 0)},
        {"name": "type", "pattern": r"\b(Any|Array|Boolean|Byte|Char|Double|Float|Int|Long|Nothing|Short|String|Unit|List|Map|Set|MutableList|MutableMap|MutableSet|Sequence|Iterable|Collection|HashMap|LinkedHashMap|TreeMap|HashSet|LinkedHashSet|TreeSet|ArrayList|LinkedList|Pair|Triple|Result)\b", "color": _c(42, 161, 152)},
        {"name": "number", "pattern": r"\b(0x[0-9a-fA-F]+|0b[01]+|\d+(\.\d+)?([eE][+-]?\d+)?[fFlL]?)\b", "color": _c(203, 75, 22)},
    ],
    "swift": [
        {"name": "comment", "pattern": r"(//.*$|/\*[\s\S]*?\*/)", "color": _c(149, 168, 184), "flags": "MULTILINE|DOTALL"},
        {"name": "string", "pattern": r'(?<!\\)("""[\s\S]*?"""|"[^"]*"|\'[^\']*\')', "color": _c(220, 50, 47)},
        {"name": "annotation", "pattern": r"@\w+", "color": _c(189, 147, 249)},
        {"name": "keyword", "pattern": r"\b(associatedtype|class|deinit|enum|extension|func|import|init|inout|internal|let|operator|private|protocol|public|rethrows|static|struct|subscript|typealias|var|break|case|continue|default|defer|do|else|fallthrough|for|guard|if|in|repeat|return|switch|where|while|as|catch|dynamicType|false|is|nil|rethrows|super|self|Self|throw|throws|true|try)\b", "color": _c(133, 153, 0)},
        {"name": "type", "pattern": r"\b(Any|AnyObject|Array|Bool|Character|ClosedRange|CountableClosedRange|CountableRange|Dictionary|Double|Float|Hashable|Int|Int8|Int16|Int32|Int64|Optional|Range|Set|String|UInt|UInt8|UInt16|UInt32|UInt64|Void)\b", "color": _c(42, 161, 152)},
        {"name": "number", "pattern": r"\b(0x[0-9a-fA-F]+|0b[01]+|0o[0-7]+|\d+(\.\d+)?([eE][+-]?\d+)?[fFlLdD]?)\b", "color": _c(203, 75, 22)},
    ],
    "scala": [
        {"name": "comment", "pattern": r"(//.*$|/\*[\s\S]*?\*/)", "color": _c(149, 168, 184), "flags": "MULTILINE|DOTALL"},
        {"name": "string", "pattern": r'(?<!\\)("""[\s\S]*?"""|"[^"]*"|\'[^\']*\')', "color": _c(220, 50, 47)},
        {"name": "annotation", "pattern": r"@\w+", "color": _c(189, 147, 249)},
        {"name": "keyword", "pattern": r"\b(abstract|case|catch|class|def|do|else|extends|false|final|finally|for|forSome|if|implicit|import|lazy|match|new|null|object|override|package|private|protected|return|sealed|super|this|throw|trait|true|try|type|val|var|while|with|yield)\b", "color": _c(133, 153, 0)},
        {"name": "number", "pattern": r"\b(0x[0-9a-fA-F]+|0b[01]+|\d+(\.\d+)?([eE][+-]?\d+)?[fFdDlL]?)\b", "color": _c(203, 75, 22)},
    ],
    "lua": [
        {"name": "comment", "pattern": r"(--.*$|--\[\[[\s\S]*?\]\])", "color": _c(149, 168, 184), "flags": "MULTILINE|DOTALL"},
        {"name": "string", "pattern": r'(?<!\\)(\[\[[\s\S]*?\]\]|"[^"]*"|\'[^\']*\')', "color": _c(220, 50, 47)},
        {"name": "keyword", "pattern": r"\b(and|break|do|else|elseif|end|false|for|function|goto|if|in|local|nil|not|or|repeat|return|then|true|until|while)\b", "color": _c(133, 153, 0)},
        {"name": "builtin", "pattern": r"\b(print|type|tostring|tonumber|error|assert|pcall|xpcall|require|module|package|pairs|ipairs|next|select|unpack|rawget|rawset|rawequal|rawlen|setmetatable|getmetatable|string|table|math|io|os|debug|coroutine|bit32|utf8)\b", "color": _c(42, 161, 152)},
        {"name": "number", "pattern": r"\b(0x[0-9a-fA-F]+|\d+(\.\d+)?([eE][+-]?\d+)?)\b", "color": _c(203, 75, 22)},
    ],
    "perl": [
        {"name": "comment", "pattern": r"(#.*$|=begin\s+\w[\s\S]*?=end)", "color": _c(149, 168, 184), "flags": "MULTILINE|DOTALL"},
        {"name": "string", "pattern": r'(?<!\\)("[^"]*"|\'[^\']*\')', "color": _c(220, 50, 47)},
        {"name": "variable", "pattern": r"[\$@%&]\w+", "color": _c(189, 147, 249)},
        {"name": "keyword", "pattern": r"\b(__DATA__|__END__|__FILE__|__LINE__|__PACKAGE__|abs|accept|alarm|atan2|bind|binmode|bless|break|caller|chdir|chmod|chomp|chop|chown|chr|chroot|close|closedir|connect|cos|crypt|dbmclose|dbmopen|defined|delete|die|do|dump|each|endgrent|endhostent|endnetent|endprotoent|endpwent|endservent|eof|eval|exec|exists|exit|exp|fcntl|fileno|flock|fork|format|formline|getc|getgrent|getgrgid|getgrnam|gethostbyaddr|gethostbyname|gethostent|getlogin|getnetbyaddr|getnetbyname|getnetent|getpeername|getpgrp|getppid|getpriority|getprotobyname|getprotobynumber|getprotoent|getpwent|getpwnam|getpwuid|getservbyname|getservbyport|getservent|getsockname|getsockopt|glob|gmtime|goto|grep|hex|import|index|int|ioctl|join|keys|kill|last|lc|lcfirst|length|link|listen|local|localtime|log|lstat|map|mkdir|msgctl|msgget|msgrcv|msgsnd|my|next|no|oct|open|opendir|ord|our|pack|package|pipe|pop|pos|print|printf|push|quotemeta|rand|read|readdir|readline|readlink|recv|redo|ref|rename|require|reset|reverse|rindex|rmdir|say|scalar|seek|seekdir|select|semctl|semget|semop|send|setgrent|sethostent|setnetent|setpgrp|setpriority|setprotoent|setpwent|setservent|setsockopt|shift|shmctl|shmget|shmread|shmwrite|shutdown|sin|sleep|socket|socketpair|sort|splice|split|sprintf|sqrt|srand|stat|study|substr|symlink|syscall|sysopen|sysread|sysseek|system|syswrite|tell|telldir|tie|tied|time|times|truncate|uc|ucfirst|umask|undef|unlink|unpack|unshift|untie|use|utime|values|vec|wait|waitpid|wantarray|warn|write)\b", "color": _c(133, 153, 0)},
        {"name": "number", "pattern": r"\b(0x[0-9a-fA-F]+|0b[01]+|0[0-7]+|\d+(\.\d+)?([eE][+-]?\d+)?[i]?)\b", "color": _c(203, 75, 22)},
    ],
    "r": [
        {"name": "comment", "pattern": r"#.*$", "color": _c(149, 168, 184), "flags": "MULTILINE"},
        {"name": "string", "pattern": r'(?<!\\)("[^"]*"|\'[^\']*\')', "color": _c(220, 50, 47)},
        {"name": "keyword", "pattern": r"\b(if|else|for|while|repeat|in|next|break|function|return|switch|tryCatch|stop|warning|message|cat|print|require|library|source|assign|get|exists|is\.|as\.\.\.|c|list|vector|matrix|data\.frame|factor|character|numeric|integer|logical|complex|raw|list|environment|NULL|NA|NaN|Inf|TRUE|FALSE)\b", "color": _c(133, 153, 0)},
        {"name": "number", "pattern": r"\b\d+(\.\d+)?([eE][+-]?\d+)?[iL]?\b", "color": _c(203, 75, 22)},
    ],
    "julia": [
        {"name": "comment", "pattern": r"(#.*$|#=[\s\S]*?=#)", "color": _c(149, 168, 184), "flags": "MULTILINE|DOTALL"},
        {"name": "string", "pattern": r'(?<!\\)("[^"]*"|\'[^\']*\'|`[^`]*`)', "color": _c(220, 50, 47)},
        {"name": "keyword", "pattern": r"\b(baremodule|begin|break|catch|const|continue|do|else|elseif|end|export|false|finally|for|function|global|if|import|in|isa|let|local|macro|module|not|nothing|or|out|return|struct|true|try|type|typeof|using|while)\b", "color": _c(133, 153, 0)},
        {"name": "macro", "pattern": r"@\w+", "color": _c(189, 147, 249)},
        {"name": "number", "pattern": r"\b(0x[0-9a-fA-F]+|0o[0-7]+|0b[01]+|\d+(\.\d+)?([eE][+-]?\d+)?[imfFrRlL]?)\b", "color": _c(203, 75, 22)},
    ],
    "haskell": [
        {"name": "comment", "pattern": r"(--.*$|{-[\s\S]*?-})", "color": _c(149, 168, 184), "flags": "MULTILINE|DOTALL"},
        {"name": "string", "pattern": r'(?<!\\)("[^"]*"|\'[^\']*\')', "color": _c(220, 50, 47)},
        {"name": "keyword", "pattern": r"\b(case|class|data|default|deriving|do|else|forall|hiding|if|import|in|infix|infixl|infixr|instance|let|module|newtype|of|qualified|then|type|where)\b", "color": _c(133, 153, 0)},
        {"name": "number", "pattern": r"\b(0x[0-9a-fA-F]+|0o[0-7]+|0b[01]+|\d+(\.\d+)?([eE][+-]?\d+)?[eEi]?)\b", "color": _c(203, 75, 22)},
    ],
    "dart": [
        {"name": "comment", "pattern": r"(//.*$|/\*[\s\S]*?\*/)", "color": _c(149, 168, 184), "flags": "MULTILINE|DOTALL"},
        {"name": "string", "pattern": r'(?<!\\)("""[\s\S]*?"""|"[^"]*"|\'[^\']*\')', "color": _c(220, 50, 47)},
        {"name": "annotation", "pattern": r"@\w+", "color": _c(189, 147, 249)},
        {"name": "keyword", "pattern": r"\b(abstract|as|assert|async|await|break|case|catch|class|const|continue|covariant|default|deferred|do|dynamic|else|enum|export|extends|extension|external|factory|false|final|finally|for|function|get|hide|if|implements|import|in|interface|is|late|let|library|mixin|new|null|on|operator|part|required|rethrow|return|set|show|static|super|switch|sync|this|throw|true|try|var|void|while|with|yield)\b", "color": _c(133, 153, 0)},
        {"name": "number", "pattern": r"\b(0x[0-9a-fA-F]+|0b[01]+|\d+(\.\d+)?([eE][+-]?\d+)?[fFdD]?)\b", "color": _c(203, 75, 22)},
    ],
    "elixir": [
        {"name": "comment", "pattern": r"#.*$", "color": _c(149, 168, 184), "flags": "MULTILINE"},
        {"name": "string", "pattern": r'(?<!\\)("""[\s\S]*?"""|"[^"]*"|\'[^\']*\')', "color": _c(220, 50, 47)},
        {"name": "atom", "pattern": r":\w+", "color": _c(42, 161, 152)},
        {"name": "keyword", "pattern": r"\b(after|and|case|catch|cond|def|defmodule|defp|defprotocol|defimpl|defstruct|defmacro|defmacrop|defdelegate|defexception|defoverridable|do|else|end|fn|for|if|in|import|quote|raise|receive|require|rescue|try|unless|unquote|unquote_splicing|use|when)\b", "color": _c(133, 153, 0)},
        {"name": "number", "pattern": r"\b(0x[0-9a-fA-F]+|0o[0-7]+|0b[01]+|\d+(\.\d+)?([eE][+-]?\d+)?[n]?)\b", "color": _c(203, 75, 22)},
    ],
    "matlab": [
        {"name": "comment", "pattern": r"(%.*$|%\{[\s\S]*?%\})", "color": _c(149, 168, 184), "flags": "MULTILINE|DOTALL"},
        {"name": "string", "pattern": r'(?<!\\)("[^"]*"|\'[^\']*\')', "color": _c(220, 50, 47)},
        {"name": "keyword", "pattern": r"\b(break|case|catch|continue|else|elseif|end|for|function|if|in|nargin|nargout|otherwise|parfor|persistent|return|spmd|switch|try|while)\b", "color": _c(133, 153, 0)},
        {"name": "number", "pattern": r"\b\d+(\.\d+)?([eE][+-]?\d+)?[ij]?\b", "color": _c(203, 75, 22)},
    ],
    "bash": [
        {"name": "comment", "pattern": r"#.*$", "color": _c(149, 168, 184), "flags": "MULTILINE"},
        {"name": "string", "pattern": r'(?<!\\)("[^"]*"|\'[^\']*\'|`[^`]*`)', "color": _c(220, 50, 47)},
        {"name": "variable", "pattern": r"\$\w+|\$\{[^}]+\}", "color": _c(189, 147, 249)},
        {"name": "keyword", "pattern": r"\b(if|then|else|elif|fi|for|while|do|done|case|esac|in|function|return|exit|local|export|source|alias|unalias|bg|fg|jobs|kill|wait|eval|exec|set|unset|shift|trap|read|echo|printf|test|true|false|break|continue)\b", "color": _c(133, 153, 0)},
        {"name": "number", "pattern": r"\b\d+\b", "color": _c(203, 75, 22)},
    ],
    "powershell": [
        {"name": "comment", "pattern": r"(#.*$|<#[\s\S]*?#>)", "color": _c(149, 168, 184), "flags": "MULTILINE|DOTALL"},
        {"name": "string", "pattern": r'(?<!\\)("[^"]*"|\'[^\']*\')', "color": _c(220, 50, 47)},
        {"name": "variable", "pattern": r"\$\w+", "color": _c(189, 147, 249)},
        {"name": "keyword", "pattern": r"\b(begin|break|catch|class|continue|data|define|do|dynamicparam|else|elseif|end|exit|filter|finally|for|foreach|from|function|if|in|inlinescript|param|process|return|switch|throw|trap|try|until|using|while)\b", "color": _c(133, 153, 0)},
        {"name": "number", "pattern": r"\b(0x[0-9a-fA-F]+|\d+(\.\d+)?([eE][+-]?\d+)?[dDlL]?)\b", "color": _c(203, 75, 22)},
    ],
    "assembly": [
        {"name": "comment", "pattern": r"(;.*$|/\*[\s\S]*?\*/)", "color": _c(149, 168, 184), "flags": "MULTILINE|DOTALL"},
        {"name": "string", "pattern": r'"[^"]*"', "color": _c(220, 50, 47)},
        {"name": "directive", "pattern": r"^\s*\.\w+", "color": _c(189, 147, 249), "flags": "MULTILINE"},
        {"name": "keyword", "pattern": r"\b(section|global|extern|data|bss|text|segment|align|db|dw|dd|dq|dt|resb|resw|resd|resq|rest|times|equ|incbin|bits|org|start|end|proc|endp|assume|model|code|code32|code64)\b", "color": _c(133, 153, 0)},
        {"name": "register", "pattern": r"\b(eax|ebx|ecx|edx|esi|edi|ebp|esp|ax|bx|cx|dx|si|di|bp|sp|al|ah|bl|bh|cl|ch|dl|dh|rax|rbx|rcx|rdx|rsi|rdi|rbp|rsp|r8|r9|r10|r11|r12|r13|r14|r15|xmm0|xmm1|xmm2|xmm3|xmm4|xmm5|xmm6|xmm7|xmm8|xmm9|xmm10|xmm11|xmm12|xmm13|xmm14|xmm15|ymm0|ymm1|ymm2|ymm3|ymm4|ymm5|ymm6|ymm7|ymm8|ymm9|ymm10|ymm11|ymm12|ymm13|ymm14|ymm15|cr0|cr2|cr3|cr4|cr8|dr0|dr1|dr2|dr3|dr6|dr7|es|cs|ss|ds|fs|gs)\b", "color": _c(42, 161, 152)},
        {"name": "instruction", "pattern": r"\b(mov|movzx|movsx|push|pop|add|sub|mul|imul|div|idiv|inc|dec|neg|not|and|or|xor|shl|shr|sal|sar|rol|ror|rcl|rcr|bt|bts|btr|btc|bsf|bsr|cmp|test|jmp|je|jne|jz|jnz|ja|jae|jb|jbe|jg|jge|jl|jle|jo|jno|js|jns|jp|jnp|loop|loope|loopne|call|ret|retn|retf|enter|leave|int|into|iret|iretd|iretq|syscall|sysenter|sysexit|sysret|cpuid|rdtsc|rdtscp|lfence|mfence|sfence|pause|nop|xchg|bswap|cmpxchg|cmpxchg8b|lock|rep|repe|repz|repne|repnz|insb|insw|insd|outsb|outsw|outsd|movsb|movsw|movsd|movsq|cmpsb|cmpsw|cmpsd|cmpsq|stosb|stosw|stosd|stosq|lodsb|lodsw|lodsd|lodsq|scasb|scasw|scasd|scasq)\b", "color": _c(133, 153, 0)},
        {"name": "number", "pattern": r"\b(0x[0-9a-fA-F]+|0b[01]+|0o[0-7]+|\d+(\.\d+)?[hHbBoOdDqQwWtTyY]?)\b", "color": _c(203, 75, 22)},
    ],
    "objectivec": [
        {"name": "comment", "pattern": r"(//.*$|/\*[\s\S]*?\*/)", "color": _c(149, 168, 184), "flags": "MULTILINE|DOTALL"},
        {"name": "string", "pattern": r'(?<!\\)("@[^"]*"|"[^"]*"|\'[^\']*\')', "color": _c(220, 50, 47)},
        {"name": "keyword", "pattern": r"\b(@interface|@implementation|@end|@protocol|@property|@synthesize|@dynamic|@public|@protected|@private|@class|@selector|@encode|@defs|@try|@catch|@finally|@throw|@autoreleasepool|@synchronized|@available|@import|@package|@optional|@required|BOOL|YES|NO|nil|Nil|NULL|self|super|_cmd|IMP|SEL|Class|id|struct|enum|union|typedef|const|static|extern|volatile|register|auto|return|if|else|for|while|do|switch|case|default|break|continue|goto|sizeof|typeof)\b", "color": _c(133, 153, 0)},
        {"name": "number", "pattern": r"\b(0x[0-9a-fA-F]+|0b[01]+|\d+(\.\d+)?([eE][+-]?\d+)?[fFlLuU]*)\b", "color": _c(203, 75, 22)},
    ],
    "xml": [
        {"name": "comment", "pattern": r"<!--[\s\S]*?-->", "color": _c(149, 168, 184), "flags": "DOTALL"},
        {"name": "tag", "pattern": r"</?[a-zA-Z][\w:-]*", "color": _c(80, 250, 123)},
        {"name": "attr_name", "pattern": r"\s[a-zA-Z][\w:-]*(?==)", "color": _c(189, 147, 249)},
        {"name": "string_attr", "pattern": r'=\s*"[^"]*"|=\s*\'[^\']*\'', "color": _c(220, 50, 47)},
        {"name": "entity", "pattern": r"&\w+;", "color": _c(203, 75, 22)},
        {"name": "cdata", "pattern": r"<!\[CDATA\[[\s\S]*?\]\]>", "color": _c(149, 168, 184), "flags": "DOTALL"},
    ],
    "html": [
        {"name": "comment", "pattern": r"<!--[\s\S]*?-->", "flags": "DOTALL"},
        {"name": "tag", "pattern": r"<(/[a-zA-Z][^>]*)?>", "color": _c(80, 250, 123)},
        {"name": "attr_name", "pattern": r"\s([a-zA-Z-]+)(?==)", "color": _c(189, 147, 249)},
        {"name": "string_attr", "pattern": r'=\s*("[^"]*"|\'[^\']*\')', "color": _c(220, 50, 47)},
    ],
    "css": [
        {"name": "comment", "pattern": r"/\*[\s\S]*?\*/", "flags": "DOTALL"},
        {"name": "selector", "pattern": r"^[^\s{][^{]*", "color": _c(248, 139, 0), "flags": "MULTILINE"},
        {"name": "property", "pattern": r"\b([a-zA-Z-]+)\s*:", "color": _c(42, 161, 152)},
        {"name": "value", "pattern": r":[^;]+(?=;)", "color": _c(203, 75, 22)},
    ],
    "json": [
        {"name": "key", "pattern": r'"[a-zA-Z_][a-zA-Z0-9_]*"\s*:', "color": _c(42, 161, 152)},
        {"name": "string", "pattern": r'(?<!\\)(".*?")', "color": _c(220, 50, 47)},
        {"name": "number", "pattern": r"\b-?\d+(\.\d+)?\b", "color": _c(203, 75, 22)},
        {"name": "bool_null", "pattern": r"\b(true|false|null)\b", "color": _c(189, 147, 249)},
    ],
    "yaml": [
        {"name": "comment", "pattern": r"#.*$", "color": _c(149, 168, 184), "flags": "MULTILINE"},
        {"name": "string", "pattern": r'(?<!\\)("[^"]*"|\'[^\']*\')', "color": _c(220, 50, 47)},
        {"name": "key", "pattern": r"^[a-zA-Z_][\w.-]*\s*:", "color": _c(42, 161, 152), "flags": "MULTILINE"},
        {"name": "keyword", "pattern": r"\b(true|false|null|~|yes|no|on|off)\b", "color": _c(189, 147, 249)},
        {"name": "number", "pattern": r"\b(-?\d+(\.\d+)?([eE][+-]?\d+)?|0x[0-9a-fA-F]+|0o[0-7]+|0b[01]+)\b", "color": _c(203, 75, 22)},
        {"name": "anchor", "pattern": r"[&*]\w+", "color": _c(133, 153, 0)},
    ],
    "toml": [
        {"name": "comment", "pattern": r"#.*$", "color": _c(149, 168, 184), "flags": "MULTILINE"},
        {"name": "string", "pattern": r'(?<!\\)("[^"]*"|\'[^\']*\')', "color": _c(220, 50, 47)},
        {"name": "key", "pattern": r"^[a-zA-Z_][\w.-]*\s*=", "color": _c(42, 161, 152), "flags": "MULTILINE"},
        {"name": "table", "pattern": r"^\[[^\]]+\]", "color": _c(133, 153, 0), "flags": "MULTILINE"},
        {"name": "keyword", "pattern": r"\b(true|false)\b", "color": _c(189, 147, 249)},
        {"name": "number", "pattern": r"\b(-?\d+(\.\d+)?([eE][+-]?\d+)?|0x[0-9a-fA-F]+|0o[0-7]+|0b[01]+)\b", "color": _c(203, 75, 22)},
    ],
    "dockerfile": [
        {"name": "comment", "pattern": r"#.*$", "color": _c(149, 168, 184), "flags": "MULTILINE"},
        {"name": "instruction", "pattern": r"^(FROM|RUN|CMD|LABEL|EXPOSE|ENV|ADD|COPY|ENTRYPOINT|VOLUME|USER|WORKDIR|ARG|ONBUILD|STOPSIGNAL|HEALTHCHECK|SHELL)\b", "color": _c(133, 153, 0), "flags": "MULTILINE"},
        {"name": "string", "pattern": r'(?<!\\)("[^"]*"|\'[^\']*\')', "color": _c(220, 50, 47)},
        {"name": "variable", "pattern": r"\$\w+|\$\{[^}]+\}", "color": _c(189, 147, 249)},
        {"name": "number", "pattern": r"\b\d+\b", "color": _c(203, 75, 22)},
    ],
    "markdown": [
        {"name": "heading", "pattern": r"^#{1,6}\s.*$", "color": _c(0, 128, 0), "flags": "MULTILINE"},
        {"name": "bold", "pattern": r"\*\*[^*]+\*\*", "font_style": "Bold"},
        {"name": "italic", "pattern": r"\*[^*]+\*", "font_style": "Italic"},
        {"name": "code", "pattern": r"`[^`]+`|``[\s\S]*?``", "color": _c(203, 75, 22)},
        {"name": "link", "pattern": r"\[.*?\]\(.*?\)", "color": _c(42, 161, 152), "underline": True},
    ],
}


# ════════════════════════════════════════════════════════════════
# UZATMA -> DİL EŞLEŞTİRME
# ════════════════════════════════════════════════════════════════

EXTENSION_MAP = {
    # Python
    ".py": "python", ".pyw": "python", ".pyi": "python",
    # JavaScript
    ".js": "javascript", ".jsx": "javascript", ".mjs": "javascript", ".cjs": "javascript",
    # TypeScript
    ".ts": "typescript", ".tsx": "typescript", ".mts": "typescript", ".cts": "typescript",
    # Web
    ".html": "html", ".htm": "html", ".xhtml": "html",
    ".css": "css", ".scss": "css", ".less": "css",
    # C
    ".c": "c", ".h": "c",
    # C++
    ".cpp": "cpp", ".hpp": "cpp", ".cxx": "cpp", ".hxx": "cpp",
    ".cc": "cpp", ".hh": "cpp",
    # C#
    ".cs": "csharp",
    # Java
    ".java": "java",
    # Kotlin
    ".kt": "kotlin", ".kts": "kotlin",
    # Swift
    ".swift": "swift",
    # Go
    ".go": "go",
    # Rust
    ".rs": "rust",
    # Ruby
    ".rb": "ruby", ".erb": "ruby", ".rake": "ruby",
    # PHP
    ".php": "php",
    # SQL
    ".sql": "sql",
    # Scala
    ".scala": "scala",
    # Lua
    ".lua": "lua",
    # Perl
    ".pl": "perl", ".pm": "perl",
    # R
    ".r": "r", ".R": "r",
    # Julia
    ".jl": "julia",
    # Haskell
    ".hs": "haskell", ".lhs": "haskell",
    # Dart
    ".dart": "dart",
    # Elixir
    ".ex": "elixir", ".exs": "elixir",
    # MATLAB/Objective-C
    ".m": "matlab",
    # Assembly
    ".asm": "assembly", ".s": "assembly", ".S": "assembly",
    # Shell
    ".sh": "bash", ".bash": "bash", ".zsh": "bash", ".fish": "bash",
    # PowerShell
    ".ps1": "powershell", ".psm1": "powershell", ".psd1": "powershell",
    # Data
    ".json": "json", ".jsonl": "json",
    ".xml": "xml",
    ".yaml": "yaml", ".yml": "yaml",
    ".toml": "toml",
    # Config
    ".cfg": None, ".ini": None, ".conf": None,
    # Documentation
    ".md": "markdown", ".markdown": "markdown", ".rst": None, ".txt": None,
    # Other
    ".dockerfile": "dockerfile", ".Dockerfile": "dockerfile",
    ".gitignore": None, ".gitattributes": None,
    ".env": None,
}
