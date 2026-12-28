// Shared numbered feature-directory lookup for both Node Brain commands.
import fs from 'node:fs';
import path from 'node:path';
const stub=/^[a-z0-9]+(?:-[a-z0-9]+)*$/;
const numbered=/^([0-9]{3})-([a-z0-9]+(?:-[a-z0-9]+)*)$/;
export function featureStub(name){return numbered.exec(name)?.[2]??name}
export function featureNames(root){
 let info;
 try{info=fs.lstatSync(root)}catch(e){if(e.code==='ENOENT')return [];throw e}
 if(!info.isDirectory()||info.isSymbolicLink())throw Error('invalid feature root: '+root);
 const names=[],numbers=new Set();
 for(const entry of fs.readdirSync(root,{withFileTypes:true}).sort((a,b)=>a.name.localeCompare(b.name,'en'))){
  if(entry.isSymbolicLink())throw Error('unsafe feature symlink: '+path.join(root,entry.name));
  if(!entry.isDirectory())continue;
  const m=numbered.exec(entry.name);
  if(!m||m[1]==='000')throw Error('expected NNN-<stub> feature directory: '+path.join(root,entry.name));
  if(numbers.has(m[1]))throw Error('duplicate feature number: '+m[1]);
  numbers.add(m[1]);names.push(entry.name);
 }
 return names;
}
export function resolveFeature(root,value,{create=false,allowMissing=false}={}){
 if(!stub.test(value))throw Error('invalid feature identifier: '+value);
 const names=featureNames(root);
 if(numbered.test(value)){
  if(names.includes(value))return value;
  throw Error('unknown numbered feature: '+value);
 }
 const matches=names.filter(n=>featureStub(n)===value);
 if(matches.length>1)throw Error('ambiguous feature stub: '+value+'; use the full numbered name');
 if(matches.length)return matches[0];
 if(create){
  const number=Math.max(0,...names.map(n=>Number(n.slice(0,3))))+1;
  if(number>999)throw Error('exhausted feature numbers (001-999)');
  return String(number).padStart(3,'0')+'-'+value;
 }
 if(allowMissing)return value;
 throw Error('unknown feature: '+value);
}
