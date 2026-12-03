"""Execute the frontend port expansion used after saved rig changes."""
import base64
import pathlib
import shutil
import subprocess


def test_saved_dual_card_can_expand_to_nine_without_changing_other_cards():
    node=shutil.which('node')
    assert node, 'Node is required for executable frontend verification'
    source=(pathlib.Path(__file__).parents[1]/'web/js/cross-view-ports.js').read_bytes()
    url='data:text/javascript;base64,'+base64.b64encode(source).decode()
    script=f"import {{crossViewInputs}} from '{url}';\n"+'''
    import assert from 'node:assert/strict';
    const name='cross_view_object_consistency';
    const old=[{format:'saved'}];
    assert.equal(crossViewInputs('another_card',{},old),old);
    assert.equal(crossViewInputs(name,{rig_json:'bad'},old),old);
    const make=ids=>({rig_json:JSON.stringify({camera_ids:ids,topics:{a:{rgb:'/a'},b:{rgb:'/b'},c:{rgb:'/c'}}})});
    const dual=crossViewInputs(name,make(['a','b']),old);
    const triple=crossViewInputs(name,make(['a','b','c']),dual);
    assert.equal(dual.length,6);assert.equal(triple.length,9);
    assert.deepEqual(triple.slice(0,6),dual);
    assert.equal(triple[6].topic,'/c');assert.equal(triple[8].name,'c_depth');
    assert.equal(triple[8].topic,undefined);
    '''
    subprocess.run([node,'--input-type=module','-e',script],check=True)


def test_canvas_module_parses_and_saved_config_rebuilds_real_refresh_hook():
    node=shutil.which('node')
    web=pathlib.Path(__file__).parents[1]/'web/js'
    canvas=(web/'canvas.js').read_text(encoding='utf-8')
    subprocess.run([node,'--input-type=module','--check'],input=canvas,text=True,encoding="utf-8",check=True)
    start=canvas.index('async function _fetchTopicsFromDriver(')
    end=canvas.index('\n}\n',start)+2
    function=canvas[start:end]
    url='data:text/javascript;base64,'+base64.b64encode((web/'cross-view-ports.js').read_bytes()).decode()
    script=f"import {{crossViewInputs}} from '{url}';\n"+'''
    import assert from 'node:assert/strict';
    const inputKey=()=>'',inputArgs=()=>({});
    const fetch=async()=>({json:async()=>({state:'idle',topic_out:[{topic:'/result',format:'data/json'}]})});
    const fetchInstanceConfig=async()=>({rig_json:JSON.stringify({camera_ids:['a','b','c']})});
    const _parseMcpCallResult=x=>x;
    let rebuilt;
    const _buildCardEl=opts=>{rebuilt=opts;return {}};
    const _makeDraggable=()=>{},_syncGeometryObservers=()=>{},_resolveAllTopics=()=>{},_scheduleRedraw=()=>{},_debouncedSave=()=>{};
    const document={dispatchEvent:()=>{}};
    const card={toolName:'cross_view_object_consistency',id:'tri',topicIn:Array(6).fill({format:'old'}),el:{querySelectorAll:()=>[],replaceWith:()=>{}}};
    '''+function+'''
    await _fetchTopicsFromDriver(card,[],{force:true});
    assert.equal(card.topicIn.length,9);
    assert.equal(rebuilt.topicIn.length,9);
    '''
    subprocess.run([node,'--input-type=module','-e',script],check=True)
