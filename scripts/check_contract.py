"""Offline consistency checks for this repository's contract files."""
from pathlib import Path
import json,subprocess,sys
import yaml
from openapi_spec_validator import validate_spec
ROOT=Path(__file__).resolve().parents[1]
def check():
 m=json.loads((ROOT/'product.json').read_text());spec=yaml.safe_load((ROOT/'openapi.yaml').read_text());validate_spec(spec)
 assert m.get('status')!='retired','Retired products must not advertise active operations'
 assert m['base_url'].rstrip('/') in [x['url'].rstrip('/') for x in spec['servers']], 'API base URL differs'
 for name,ep in m.get('endpoints',{}).items():
  assert ep['method'].lower() in spec['paths'].get(ep['path'],{}),f'Endpoint mismatch: {name}'
 products=m.get('products',[])
 assert m['mode']=='sync' and products
 schema=spec['paths']['/v1/check']['post']['requestBody']['content']['application/json']['schema']
 assert set(schema['properties']['service_type']['enum'])=={p['type'] for p in products}
 result=spec['components']['schemas']['CheckResult']['properties']
 assert set(result)=={key for p in products for key in p['fields']}
 for p in products:
  for filename in ['README.md','llms.txt']:
   text=(ROOT/filename).read_text()
   assert p['docs_url'] in text and 'NOT_FOUND' in text, filename
 if 'avatar' in result:
  assert result['avatar']['type']=='boolean'
 if 'banned' in result:
  assert result['banned']['type']=='boolean' and result['banned']['nullable']
 test=ROOT/'tests/test_contract.py'
 if test.exists():subprocess.run([sys.executable,str(test)],cwd=ROOT,check=True)
 print('Contract checks passed.')
if __name__=='__main__':check()
