"use strict";
const test=require("node:test"),assert=require("node:assert/strict");
const {create,KEY}=require("../assets/js/learning-progress.js");
function memory(initial={}){const map=new Map(Object.entries(initial));return {getItem:k=>map.has(k)?map.get(k):null,setItem:(k,v)=>map.set(k,v),removeItem:k=>map.delete(k),map}}
test("opt in by default",()=>{const s=memory(),p=create(s);assert.equal(p.isEnabled(),false);assert.equal(s.map.size,0)});
test("enable then record aggregate only",()=>{const s=memory(),p=create(s);assert.equal(p.enable(),true);assert.equal(p.record("demo-fractions-demo-p1",true),true);assert.deepEqual(p.get("demo-fractions-demo-p1"),{attempts:1,correct:1});assert.equal(s.getItem(KEY).includes("3/4"),false)});
test("wrong attempt increments only attempts",()=>{const p=create(memory());p.enable();p.record("x",false);assert.deepEqual(p.get("x"),{attempts:1,correct:0})});
test("reinitialize reads opted-in progress",()=>{const s=memory(),p=create(s);p.enable();p.record("x",true);assert.deepEqual(create(s).get("x"),{attempts:1,correct:1})});
test("disable removes all data",()=>{const s=memory(),p=create(s);p.enable();p.record("x",true);assert.equal(p.disable(),true);assert.equal(s.getItem(KEY),null);assert.equal(p.isEnabled(),false)});
test("invalid ID rejected",()=>{const p=create(memory());p.enable();assert.equal(p.record("../x",true),false)});
test("no storage does not crash",()=>{const p=create(null);assert.equal(p.enable(),false);assert.equal(p.isEnabled(),false)});
test("blocked storage fails gracefully",()=>{const p=create({getItem(){throw Error("blocked")},setItem(){throw Error("blocked")},removeItem(){throw Error("blocked")}});assert.equal(p.enable(),false)});
test("corrupted storage ignored",()=>{const p=create(memory({[KEY]:"not json"}));assert.equal(p.isEnabled(),false)});
test("unknown schema version ignored",()=>{const p=create(memory({[KEY]:JSON.stringify({version:99,enabled:true,records:{}})}));assert.equal(p.isEnabled(),false)});
test("not record unless opted in",()=>{const s=memory(),p=create(s);assert.equal(p.record("x",true),false);assert.equal(s.map.size,0)});
