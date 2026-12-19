import Ajv from 'ajv/dist/2020'
import formats from 'ajv-formats'
import {readFileSync} from 'node:fs'
import {createHash} from 'node:crypto'
import assert from 'node:assert/strict'
const ajv = new Ajv({strictRequired:false,strictTypes:false})
formats(ajv)
const load=(file:string)=>JSON.parse(readFileSync(file,'utf8'))
for(const name of ['event-v2','report-v2','case-v1','observation-v1']) ajv.addSchema(load(name+'.schema.json'),name)
for(const [file,row] of Object.entries<any>(load('manifest.json'))){
 assert.equal(createHash('sha256').update(readFileSync(file)).digest('hex'),row.sha256)
 assert.equal(ajv.validate(row.schema,load(file)),row.valid,file)
 console.log('OK',file)
}
