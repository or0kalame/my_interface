from typing import Dict

dicti = {'object': "sens", 'lob': "suns"}

class QueryParameter:
    OPERATOR = '='

    def __init__(self, parameter):
        self.parameter = parameter

    def __str__(self):
        return f"'{self.parameter}' {self.OPERATOR}"


class QueryRegexp(QueryParameter):
    OPERATOR = '=~'


def dict_to_query(d: Dict[str, str]) -> str:
    params = []
    for k, v in d.items():
        if isinstance(k, str):
            k = QueryParameter(k)

        if isinstance(k, QueryParameter):
            params.append(f"{k} '{v}'")
            continue

        raise NotImplementedError(f'not supported type {type(k)}')

    str_params = ', '.join(params)
    return '{' + str_params + '}'

print(QueryParameter('object'))
print(dict_to_query(dicti))