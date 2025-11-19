import { request } from "../../api/request.js";
import { manage_event_listeners } from "../../base/resources_management.js";

function add_row_to_table(data){
    document.getElementById('keys_table').innerHTML += `
        <tr>
            <td>ID: ${data.id}</td>
            <td>${data.type_of_register}</td>
            <td id="key_${data.id}"><${data.key}</td>
            <td><button class="copy_key_button" data-key_id='key_${data.id}' data-key_string='${data.key}'>Copiar llave</button></td>
        </tr>
    `
}

async function submit_request(){
    const type_of_register = document.getElementById('type_of_register').value;
    const response = await request('/request_register_key_creation','POST',{'type_of_register': type_of_register});
    console.log(response);
    add_row_to_table(response.data);
}
function copy_key(event){
    navigator.clipboard.writeText(
    event.fixed_target.dataset.key_string
    )
}
async function get_existing_keys(){
    let data_html = '<table style="width:90%;margin:auto;table-layout:fixed;" id="keys_table">';
    const response = await request('/request_register_key_creation','GET');
    const data = response.data;
    for (let key_data of data){
        console.log(key_data.key)
        data_html += `
            <tr>
                <td>ID: ${key_data.id}</td>
                <td>${key_data.type_of_register}</td>
                <td id="key_${key_data.id}"><${key_data.key}</td>
                <td><button class="copy_key_button" data-key_id='key_${key_data.id}' data-key_string='${key_data.key}'>Copiar llave</button></td>
            </tr>
        `
    }
    data_html += '</table>'

    return data_html;
}
manage_event_listeners([
    ['click','#submit_request',submit_request],
    ['click','.copy_key_button', copy_key]
]);
export default async function create_register_key(){
    get_existing_keys();
    return `
        <style>
        td{
            overflow: hidden;
            text-overflow: ellipsis; 
            white-space: nowrap; }
        </style>
        <select id="type_of_register" value="client">
            <option value="client">Cliente</option>
            <option value="instructor">Instructor</option>
        </select>
        <button id="submit_request">Submit request</button>
        ${await get_existing_keys()}
    `
}